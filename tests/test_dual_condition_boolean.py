import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dual_condition_boolean import (  # noqa: E402
    DualConditionBoolean,
    NODE_CLASS_MAPPINGS,
    NODE_DISPLAY_NAME_MAPPINGS,
)


def evaluate(value):
    node = DualConditionBoolean()
    return node.evaluate(
        a_value=str(value),
        b1_value="0",
        operator1="==",
        b2_value="1.6",
        operator2=">=",
        condition="or",
        match_output=False,
    )


class DualConditionBooleanTest(unittest.TestCase):
    def test_false_when_value_equals_zero(self):
        self.assertEqual(evaluate(0), (False, "False"))

    def test_false_when_value_is_greater_than_or_equal_to_upper_threshold(self):
        self.assertEqual(evaluate(1.6), (False, "False"))
        self.assertEqual(evaluate(2), (False, "False"))

    def test_true_when_value_is_between_thresholds(self):
        self.assertEqual(evaluate(0.1), (True, "True"))
        self.assertEqual(evaluate(1.59), (True, "True"))

    def test_connected_inputs_take_priority_over_text_fields(self):
        node = DualConditionBoolean()
        result = node.evaluate(
            a_value="999",
            b1_value="999",
            operator1="==",
            b2_value="999",
            operator2=">=",
            condition="or",
            match_output=False,
            a=0.5,
            b1=0,
            b2=1.6,
        )

        self.assertEqual(result, (True, "True"))

    def test_registers_standalone_node_name(self):
        self.assertIs(NODE_CLASS_MAPPINGS["SZ: DualConditionBoolean"], DualConditionBoolean)
        self.assertEqual(
            NODE_DISPLAY_NAME_MAPPINGS["SZ: DualConditionBoolean"],
            "SZ Dual Condition Boolean",
        )


if __name__ == "__main__":
    unittest.main()
