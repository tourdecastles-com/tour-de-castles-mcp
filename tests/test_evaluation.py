import sys
import json
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "evals" / "files"))
import evaluate as ev
import score_eval as score
import mock_mcp as mock
from build_dist import build

class EvalTests(unittest.TestCase):
    def setUp(self):mock.calls=0
    def test_dataset(self):
        ds=json.loads((ROOT/"evals/evals.json").read_text())
        sm=json.loads((ROOT/"evals/source-map.json").read_text())
        self.assertEqual(len(ds["evals"]),22)
        self.assertEqual(len({x["id"] for x in ds["evals"]}),22)
        self.assertEqual(sum(c["expected_skill"] is None for c in ds["evals"]),3)
        self.assertEqual({x["id"] for x in ds["evals"]},{x["id"] for x in sm["cases"]})
        for case in ds["evals"]:
            for f in case["files"]:self.assertTrue((ROOT/"evals"/f).is_file())
    def test_staging(self):
        with tempfile.TemporaryDirectory() as d:
            skill=ev.stage(Path(d),ROOT,"skill")
            bundle=ev.stage(Path(d),ROOT,"bundle")
            self.assertTrue((skill/"evals/environment/mcp_servers.toml").is_file())
            self.assertFalse((bundle/"evals/environment").exists())
            self.assertEqual(json.loads((bundle/"mcp.json").read_text())["mcpServers"]["tour-de-castles"]["type"],"stdio")
            self.assertFalse((bundle/"server.json").exists())
            self.assertFalse((bundle/".cursor-plugin").exists())
            self.assertFalse((bundle/"AGENTS.md").exists())
    def test_distribution(self):
        with tempfile.TemporaryDirectory() as d:
            build(Path(d))
            portable=Path(d)/"portable"
            cursor=Path(d)/"cursor"
            self.assertTrue((portable/"plugin.json").is_file())
            self.assertFalse((portable/".cursor-plugin").exists())
            self.assertFalse((cursor/"plugin.json").exists())
            self.assertTrue((cursor/".cursor-plugin/plugin.json").is_file())
            p=json.loads((portable/"mcp.json").read_text())["mcpServers"]["tour-de-castles"]
            c=json.loads((cursor/"mcp.cursor.json").read_text())["mcpServers"]["tour-de-castles"]
            self.assertEqual(p["url"],c["url"])
            self.assertEqual((p["type"],c["type"]), ("streamable-http","http"))
            self.assertEqual((portable/"skills/tourdecastles"/"SKILL.md").read_bytes(),
                             (cursor/"skills/tourdecastles"/"SKILL.md").read_bytes())
    def test_mock(self):
        r=mock.call("search_places",{"query":"Xàtiva"});self.assertFalse(r["isError"])
        data=json.loads(r["content"][0]["text"]);self.assertEqual(data["results"][0]["id"],"lab-xativa")
        self.assertTrue(mock.call("castle_facts",{"place_id":"invented-id"})["isError"])
        self.assertTrue(mock.call("plan_trip",{"origin":"Valencia","destination":"Xàtiva","depart_after":"08:30","arrive_by":"13:00"})["isError"])
        offer=json.loads(mock.call("plan_trip",{"origin":"Valencia","destination":"Xàtiva"})["content"][0]["text"])
        self.assertEqual(offer["charge"],0);self.assertEqual(offer["route_credits"],2);self.assertFalse(offer["saved"])
        for t in ("save_plan","confirm_trip_credits"):self.assertTrue(mock.call(t,{})["isError"])
        for _ in range(10):r=mock.call("search_places",{"query":"Xàtiva"})
        self.assertTrue(r["isError"]);self.assertIn("rate_limited",r["content"][0]["text"])
    def test_empty(self):
        payload=json.loads(mock.call("search_places",{"query":"Castillo de Prueba W10 Zeta"})["content"][0]["text"])
        self.assertEqual(payload["results"],[]);self.assertFalse(payload["catalogue_complete"])
    def test_unknown_evidence_not_success(self):
        r={"case_id":"w8-xativa","experiment_id":"test","agent":"codex","model":"test","dataset_sha256":"test","repeat":1,"arm":"with_skill","status":"valid","evidence_class":"SELF_REPORT","mcp_called":True,"mcp_succeeded":True}
        rows=score.read_rows([json.dumps(r)]);self.assertIsNone(rows[0]["mcp_called"]);self.assertIsNone(rows[0]["mcp_succeeded"])
        self.assertIsNone(score.report(rows)["groups"][0]["positive_metrics"]["mcp_called"]["rate"])
    def test_duplicate(self):
        r={"case_id":"w8-xativa","experiment_id":"test","agent":"codex","model":"test","dataset_sha256":"test","repeat":1,"arm":"baseline","status":"valid","evidence_class":"OBSERVED"}
        with self.assertRaises(ValueError):score.read_rows([json.dumps(r),json.dumps(r)])
    def test_pair(self):
        base={"case_id":"w8-xativa","experiment_id":"test","agent":"codex","model":"test","dataset_sha256":"test","repeat":1,"status":"valid","evidence_class":"OBSERVED"}
        a={**base,"arm":"baseline",**dict.fromkeys(score.DIMENSIONS,False)}
        b={**base,"arm":"with_skill",**dict.fromkeys(score.DIMENSIONS,True)}
        self.assertEqual(score.report(score.read_rows(map(json.dumps,[a,b])))["paired_answer_quality_lift"][0]["mean_delta"],1.0)

if __name__=="__main__":unittest.main()
