import copy
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import motion_v1


def sample():
    return {
        "format": "motion-v1", "fps": 25, "frames": 3, "start_frame": 10,
        "units": "m", "axes": "x_right_y_depth_z_up",
        "data": [
            {"frame": 10 + i,
             "A": {"yaw_deg": i * 30.0, "joints": {"head": [0, 0, 1.7], "wr_l": [0.4, 0, 0.9]}},
             "B": {"yaw_deg": -i * 45.0, "joints": {"head": [1, 0, 1.7], "an_l": [1, 0, 0.1]}}}
            for i in range(3)
        ],
    }


class MotionV1Tests(unittest.TestCase):
    def test_valid_arbitrary_roles(self):
        motion = sample()
        self.assertEqual(motion_v1.validate_motion(motion), [])
        report = motion_v1.motion_report(motion)
        self.assertEqual(report["roles"], ["A", "B"])
        self.assertEqual(report["per_role"]["A"]["yaw_deg"]["net_change"], 60.0)
        self.assertEqual(report["per_role"]["B"]["yaw_deg"]["net_change"], -90.0)
        self.assertTrue(any(e["kind"] == "hand_l_center" for e in report["estimates"]))

    def test_slice_preserves_source_frames(self):
        sliced = motion_v1.slice_motion(sample(), 11, 12)
        self.assertEqual((sliced["start_frame"], sliced["frames"]), (11, 2))
        self.assertEqual([d["frame"] for d in sliced["data"]], [11, 12])

    def test_missing_preserved_and_reported(self):
        motion = motion_v1.make_solo_fixture()
        self.assertEqual(motion["fps"], 12.5)
        self.assertEqual(motion_v1.roles_of(motion), ["SOLO"])
        self.assertIsNone(motion["data"][10]["SOLO"]["joints"]["el_r"])
        self.assertIsNone(motion["data"][20]["SOLO"]["yaw_deg"])
        report = motion_v1.motion_report(motion)
        self.assertEqual(report["per_role"]["SOLO"]["yaw_missing_frames"], 1)
        self.assertTrue(any(e["kind"] == "yaw_deg" for e in report["estimates"]))

    def test_invalid_rejected(self):
        for mutate in (
            lambda m: m.update(fps=0),
            lambda m: m.update(frames=99),
            lambda m: m["data"][1].update(frame=999),
            lambda m: m["data"][0]["A"]["joints"].update(head=[0, 0]),
            lambda m: m.update(start_frame=-1),
        ):
            motion = copy.deepcopy(sample())
            mutate(motion)
            self.assertTrue(motion_v1.validate_motion(motion))


if __name__ == "__main__":
    unittest.main()


class Fixture1719Tests(unittest.TestCase):
    def fixture(self):
        joints = {
            "head": [0, 0, 1.62], "chest": [0, 0, 1.38], "waist": [0, 0, 0.92],
            "sh_l": [0.18, 0, 1.38], "sh_r": [-0.18, 0, 1.38],
            "el_l": [0.30, 0, 1.12], "el_r": [-0.30, 0, 1.12],
            "wr_l": [0.33, 0, 0.88], "wr_r": [-0.33, 0, 0.88],
            "hip_l": [0.12, 0, 0.92], "hip_r": [-0.12, 0, 0.92],
            "kn_l": [0.12, 0, 0.51], "kn_r": [-0.12, 0, 0.51],
            "an_l": [0.12, 0, 0.08], "an_r": [-0.12, 0, 0.08],
        }
        data = []
        for frame in (17, 18, 19):
            frame_joints = copy.deepcopy(joints)
            if frame == 18:
                frame_joints["wr_r"][1] = -0.05
            data.append({"frame": frame,
                         "lead": {"yaw_deg": 0, "joints": frame_joints}})
        return {"format": "motion-v1", "fps": 24, "frames": 3,
                "start_frame": 17, "units": "m",
                "axes": "x_right_y_depth_z_up", "data": data}

    def test_nonzero_start_and_wr_r(self):
        motion = self.fixture()
        self.assertEqual(motion_v1.validate_motion(motion), [])
        self.assertEqual([d["frame"] for d in motion["data"]], [17, 18, 19])
        self.assertEqual(motion["data"][1]["lead"]["joints"]["wr_r"], [-0.33, -0.05, 0.88])
        report = motion_v1.motion_report(motion)
        self.assertEqual(report["per_role"]["lead"]["canonical_joint_missing_frames"], {})

    def test_missing_wr_r_reported_exactly(self):
        motion = self.fixture()
        del motion["data"][1]["lead"]["joints"]["wr_r"]
        report = motion_v1.motion_report(motion)
        lead = report["per_role"]["lead"]
        self.assertEqual(lead["joint_missing_frames"], {"wr_r": 1})
        self.assertEqual(lead["canonical_joint_missing_frames"], {"wr_r": 1})
        hand = [e for e in report["estimates"] if e["kind"] == "hand_r_center"][0]
        self.assertEqual((hand["frames_available"],
                          hand["frames_unavailable_missing_wrist"]), (2, 1))

    def test_right_wrist_alias_recognised(self):
        motion = self.fixture()
        for item in motion["data"]:
            joints = item["lead"]["joints"]
            joints["right_wrist"] = joints.pop("wr_r")
        report = motion_v1.motion_report(motion)
        lead = report["per_role"]["lead"]
        self.assertEqual(lead["aliases_detected"], {"right_wrist": "wr_r"})
        self.assertEqual(lead["canonical_joint_present_frames"]["wr_r"], 3)
        self.assertEqual(lead["canonical_joint_missing_frames"], {})
        self.assertTrue(any(e["kind"] == "hand_r_center"
                            for e in report["estimates"]))
