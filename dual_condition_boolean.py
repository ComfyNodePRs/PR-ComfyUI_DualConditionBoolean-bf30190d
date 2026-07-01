import re


class DualConditionBoolean:
    @classmethod
    def INPUT_TYPES(cls):
        operator_list = ["==", "!=", ">", "<", ">=", "<="]
        condition_list = ["or", "and"]
        return {
            "required": {
                "a_value": ("STRING", {"default": "", "multiline": False}),
                "b1_value": ("STRING", {"default": "0", "multiline": False}),
                "operator1": (operator_list,),
                "b2_value": ("STRING", {"default": "1.6", "multiline": False}),
                "operator2": (operator_list,),
                "condition": (condition_list,),
                "match_output": ("BOOLEAN", {"default": False}),
            },
            "optional": {
                "a": ("*",),
                "b1": ("*",),
                "b2": ("*",),
            },
        }

    RETURN_TYPES = ("BOOLEAN", "STRING")
    RETURN_NAMES = ("output", "string")
    FUNCTION = "evaluate"
    CATEGORY = "SZ Nodes/Logic"

    def evaluate(
        self,
        a_value,
        b1_value,
        operator1,
        b2_value,
        operator2,
        condition,
        match_output,
        a=None,
        b1=None,
        b2=None,
    ):
        a = self._resolve_number(a, a_value)
        b1 = self._resolve_number(b1, b1_value)
        b2 = self._resolve_number(b2, b2_value)

        first_match = self._compare(a, b1, operator1)
        second_match = self._compare(a, b2, operator2)
        if condition == "and":
            matched = first_match and second_match
        else:
            matched = first_match or second_match

        output = bool(match_output) if matched else not bool(match_output)
        return (output, str(output))

    @staticmethod
    def _resolve_number(input_value, fallback_text):
        if input_value is not None:
            return input_value

        numbers = re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", str(fallback_text))
        if not numbers:
            return 0

        value = float(numbers[0])
        if value.is_integer():
            return int(value)
        return value

    @staticmethod
    def _compare(a, b, operator):
        if operator == "==":
            return a == b
        if operator == "!=":
            return a != b
        if operator == ">":
            return a > b
        if operator == "<":
            return a < b
        if operator == ">=":
            return a >= b
        if operator == "<=":
            return a <= b
        return False


NODE_CLASS_MAPPINGS = {
    "SZ: DualConditionBoolean": DualConditionBoolean,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SZ: DualConditionBoolean": "SZ Dual Condition Boolean",
}
