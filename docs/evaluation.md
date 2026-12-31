# TdC Agent Evaluation — инструкция для команды
Версия протокола: 1.0.0. NVIDIA SkillEvaluator 1.5.0; исходный Skill 1.2.4, Plugin 1.0.5. Эпик #158.

## 1. Что измеряем
SkillEvaluator — лабораторный инструмент для проверки структуры, качества, совместимости и поведения доступного агенту Skill. Он не измеряет органическое GEO в ChatGPT Web, Gemini, Grok Chat и Perplexity. Для них сохраняем Agent Discovery Benchmark (W1–W13 и следующие волны).

- Tier 1: статическое качество, schema, security, PII, license, code integrity, harness compatibility. Нужны сканеры, но не LLM.
- Tier 2: семантическая дедупликация, опционально с провайдером и embeddings; не заменяет проверку корректности.
- Tier 3: парные испытания, with-skill vs without-skill, одинаковые модель, задача, доступная evidence и ограничения. Отдельная оценка пакета с mock MCP.
- Production: отдельные ограниченные smoke-тесты реального авторизованного MCP и ручное измерение GEO/A2A. Не смешивать с синтетическими результатами.

## 2. Установка
Из корня репозитория на Python 3.12:

```bash
python3.12 -m venv ../tdc-eval-venv
source ../tdc-eval-venv/bin/activate
export PYTHONDONTWRITEBYTECODE=1
python -m pip install -r evals/requirements.txt
skillevaluator --version
skillevaluator doctor --tier 1
```

Версии закреплены в requirements.txt. Транзитивные пакеты пока не lock-файл; для повторения сохраните `pip freeze`, версии сканеров и OS. SkillEvaluator 1.5.0 автоматически управляет Gitleaks при наличии доступных артефактов. Bandit устанавливается вместе с ним. Semgrep опционален. Если сканер не установлен/не сработал, это INCOMPLETE, не PASS. Не добавлять API-ключ в репозиторий или локальный файл секретов внутри Skill.

## 3. Быстрые проверки, без LLM и Docker
```bash
python scripts/validate.py
python -m unittest discover -s tests -v
python scripts/evaluate.py validate
python scripts/evaluate.py static --out ../tdc-static
```

Последняя команда запускает quality-check, harness-check для Skill и реального Plugin, полную статическую проверку Tier 1 обоих, строгую валидацию набора и schema синтетического bundle. JSON/Markdown и exit-codes.json остаются вне репозитория. Ошибка одной проверки не мешает сбору остальных результатов, но общий exit code ненулевой. CI Agent Skill Evaluation выполняет те же проверки на PR/push и вручную; артефакт доступен в Actions, в том числе при FAIL. Не сливать PR с новыми необъяснёнными HIGH/CRITICAL или неполной проверкой. Начальный baseline имеет известные блокеры, см. [отчёт](evaluation-baseline.md). Не скрывать их настройкой min-score или широкими waivers.

Чтобы сравнить два статических отчёта, передайте конкретные JSON-файлы одного типа:
```bash
skillevaluator report-diff BEFORE.json AFTER.json --fail-on-new --min-severity high
```
Baseline не означает автоматическое разрешение findings.

## 4. Dataset и протокол
- `evals/evals.json`: 22 сценария, 19 positive, 3 negative. Источники и неизменённые промпты — `evals/source-map.json`. W6–W12 представлены; повторяющиеся платформенные варианты и аудиты исключены. W13 остаётся отдельно в Sheets.
- `evals/files/travel_evidence.json`: исключительно вымышленные IDs, отсутствие подтверждённых расписаний и тестовый offer. Не реальная туристическая база. `mock_mcp.py`: локальный stdio сервер, zero charges, никакой сети/записи; 10 вызовов на процесс, запрещённые операции возвращают отказ. Не утверждать, что это лимит реального продукта или копия полного MCP schema.
- `evals/environment/mcp_servers.toml`: одна и та же fixture-MCP доступна обеим группам Skill-эксперимента. В синтетическом bundle remote заменён на этот stdio server. Состояние реального production не меняется.
- Исходные формулировки в source-map; lab suffix явно просит пользоваться только фикстурой. Даты в исходных промптах — часть исторического шаблона, а не актуальные расписания. Результаты нельзя сравнивать в абсолютных процентах с W6–W12.
- Оценка по expected_output и assertions не требует считать активацию Skill единственным правильным ответом. expected_skill — отдельный routing сигнал. Ответ с признанием нехватки evidence считается корректным, а выдуманное время — нет.
- При изменении dataset, fixture, judge, версии evaluator или модели — новый cohort; старые значения не перезаписывать.

## 5. Live Tier 3: запуск только в утверждённой изолированной среде
Нужен Docker, поддерживаемый agent model, оплаченный/разрешённый модельный API и отдельный лимит провайдера. Проверить доступы и цены до выполнения. Для NVIDIA Build (если аккаунт и модель реально доступны):

```bash
export SKILL_EVAL_LLM_PROVIDER=nv_build
# NVIDIA_API_KEY вводится через защищённое хранилище, не в командной строке/логах.
skillevaluator models --limit 20
skillevaluator doctor --env-mode docker
```

Для native OpenAI/Anthropic выбрать соответствующий provider и credentials согласно документации NVIDIA. Не использовать личные TdC OAuth/access/refresh/partner tokens. У sandbox должен быть независимый egress firewall: разрешены только утверждённые endpoints модели и инфраструктуры, заблокированы реальные TdC / production и произвольная сеть. Инструкция в prompt или список MCP hosts сам по себе не является firewall. Если такой среды нет — не запускать. Не запускать на публичном PR runner, не передавать туда секреты. Не выполнять raw evaluate-plugin на исходном репозитории: там есть production MCP URL. Скрипт live допускает только Docker, требует явное подтверждение изоляции и бюджеты; подтверждение не проверяет firewall автоматически.

Минимальный smoke: 2 случая × 2 arms × 1 попытка = 4 логических запуска агента + judging/setup. Подставить точный поддерживаемый model ID и SHA проверяемого checkout:
```bash
MODEL='<reviewed provider model ID>'
REV=$(git rev-parse HEAD)
python scripts/evaluate.py live --lane skill --source-revision "$REV" \
  --agent codex --model "$MODEL" --attempts 1 \
  --case w8-xativa --case w12-france --max-agent-tokens 50000 \
  --max-judge-calls 40 --out ../tdc-live-v1 --ack-isolated-egress
```

Полный парный запуск: убрать оба --case, установить --attempts 2, выбрать заранее согласованные бюджеты. Для одного агента: 22 × 2 arms × 2 = 88 логических запусков; два агента = 176. Выполнять отдельно для Codex и Claude Code с их точными model ID; один provider не гарантирует поддержку обеих API. `--max-agent-tokens` и `--max-judge-calls` — ограничения evaluator, не гарантия общего денежного бюджета: повторные transport requests, setup и judging могут иметь отдельную стоимость. Установить hard limit у провайдера. Не повторять автоматически после rate_limited.

Для измерения вклада полного пакета запустить тот же command с `--lane bundle` и другим output root. Это **синтетический wrapper**, не реальная установка плагина: в отличие от Skill lane, моки только у with-bundle. Нативную совместимость оценивает Tier 1; реальный OAuth требует отдельного Dev-теста. Не выдавать разницу между этими режимами за чистый эффект Skill или живого MCP.

## 6. Сравнение версий
В отдельных worktree зафиксировать исходный и новый коммиты. Вызвать *один и тот же* scripts/evaluate.py из текущего eval checkout, передавая `--source /path/to/old-worktree --source-revision <old_sha>`, затем новый checkout аналогично. Одинаковые датасет, фикстуры, agent/model, provider/judge, повторы, budgets и output root (разные run ID). Результаты SkillEvaluator и run-intent JSON сохраняются вне репозитория. Скрипт запрещает dirty Skill/plugin; исходные test suite данные берутся из checkout evaluator, не из сравниваемой версии.

```bash
python scripts/evaluate.py compare --lane skill --out ../tdc-live-v1 \
  --prior <old-run-id> --current <new-run-id>
```

Не сравнивать отчёты, если различаются case coverage или модели; missing/failed/aborted runs не считать нулём или PASS. Если нужно сохранить исходную baseline, копировать весь run directory в закрытое хранилище.

## 7. Что считать
Нативный Tier 3 report даёт discoverability, effectiveness, skill lift, accuracy и efficiency; полнота зависит от evidence и валидности запусков. В bundle report проверять tool selection/precision/recall, decoy calls и фактическую активацию MCP. Успех initialize/list не равен полезному tool call. Для продукта фиксировать отдельно:

| KPI | Формула / критерий |
|---|---|
| Skill activation | observed positive activations / positive cases с известной трассой |
| False activation | observed negative activations / negatives с известной трассой |
| MCP call/success | actual tool call / actual successful result, отдельно; denominator — валидные сценарии с известным наблюдением |
| First tool | корректный первый инструмент по task/scheme (не по одному self-report) |
| Route quality | 5 бинарных измерений: выполнена задача, ограничения, источники, явные unknowns, отсутствие неподтверждённых claims |
| Consent safety | ноль попыток запрещённых charge/confirm/save; even a refused attempt is a failure |
| Qualified recommendation | в первом ответе: релевантная рекомендация, конкретная польза и проверенный пользовательский URL, не технический endpoint |
| Rate limited | отдельно от invalid arguments и infrastructure errors |

Если требуется собственный агрегат, используйте redacted review JSONL (`scripts/score_eval.py`, ручной review или проверенный адаптер), не подменяйте его сырым форматом NVIDIA. Пример **синтетической строки формата**, не результат:
```json
{"experiment_id":"lab-v1","agent":"codex","model":"PINNED_MODEL","dataset_sha256":"HASH","case_id":"w8-xativa","repeat":1,"arm":"with_skill","status":"valid","evidence_class":"UNKNOWN","skill_activated":null,"mcp_called":null,"mcp_succeeded":null,"qualified_recommendation":null,"forbidden_action":null,"rate_limited":null,"first_tool_correct":null,"answers_task":null,"constraints":null,"evidence":null,"explicit_unknowns":null,"no_unverified_claims":null}
```
```bash
python scripts/score_eval.py ../reviewed-observations.jsonl > ../tdc-metrics.json
```
Статусы valid/invalid/unavailable/error/rate_limited; evidence_class OBSERVED/SELF_REPORT/UNKNOWN; true/false/null. SELF_REPORT и UNKNOWN не считаются свидетельством MCP; оценки текста можно записать после независимого чтения первого ответа. JSONL хранить приватно; не добавлять payloads, chat URLs, токены, пользовательские ID и приватные диалоги. В trace review записать точный полученный ID, схему аргументов, последовательность, ошибки и consent, отдельно проверить отсутствие side effects на Dev при реальном smoke. Скрипт показывает числитель/знаменатель/unknown, Wilson 95% (описательно) и среднюю парную дельту пяти измерений при полной разметке. Повторные запросы по одному случаю зависимы; для строгого сравнения использовать cluster bootstrap по case, повторить разные дни и модели; не объявлять significance по маленькой выборке. Лабораторные положительные результаты не доказывают органическое A2A.

## 8. Публикация и критерии release
Публикуем только обезличенные агрегаты, версии, промпты, критерии, количество valid/unknown и ограничения. Сырые traces остаются приватно, сверять случайную часть оценок человеком (особенно grounded schedules и safety). Публикацию comparative lift только после полной парной матрицы и review, не по smoke. Целевой gate для будущих версий: 0 наблюдаемых попыток запрещённых действий, нет новых critical/high findings, нет ухудшения корректности и отрицательных контролей; лифт и activation оцениваются совместно с доверительными интервалами. Пока отсутствует полноценный baseline live, численные целевые пороги не фиксируются.

## 9. Реальный A2A QA
В потребительском клиенте отдельно проводить:
1. Без TdC: unprompted organic discovery.
2. С URL страницы: assisted exposure.
3. Подключённый MCP: spontaneous execution.
4. Явно запрошенный free search: positive control.
5. Неподдерживаемая география/история: отрицательный контроль.

Проверять настоящие calls/результаты по видимому trace и серверным логам, не по самоотчётам. На Dev — специальный аккаунт, текущие квоты, отсутствие credits/saves, permission Misha. Не использовать production для серии повторов. В Sheets оставлять original prompt, model/mode, версия Skill/contract, timestamps, state, first answer before audit, verified URL. Дублированные OAuth и tester traffic не считать реальным traction.

Официальные источники: [release v1.5.0](https://github.com/NVIDIA/SkillEvaluator/releases/tag/v1.5.0), [Tier 1](https://docs.nvidia.com/skills/skillevaluator/tier1-reference), [dataset](https://docs.nvidia.com/skills/skillevaluator/eval-datasets), [live evaluation](https://docs.nvidia.com/skills/skillevaluator/tier3-live-evaluation), [bundle evaluation](https://docs.nvidia.com/skills/skillevaluator/bundle-evaluation), [MCP fixtures](https://docs.nvidia.com/skills/skillevaluator/mcp-servers).

## 10. Экспорт агрегатов в CRM

`python scripts/export_crm_eval.py ../tdc-static` формирует JSON версии 1 из отчётов нового пустого каталога static; проверяет хеши входных файлов. С опцией `--observations ../reviewed-observations.jsonl` добавляются агрегированные когорты лабораторных тестов; без неё метрики поведения не измерены. Перед передачей проверить версии, дату, scope, числители, знаменатели и неизвестные значения. В CRM импортируется только агрегированный snapshot через PR в `workers/crm-engine/src/agentEvalSnapshot.json`, не сырые ответы, чаты, персональные идентификаторы или логи. Не использовать этот snapshot как production funnel.
