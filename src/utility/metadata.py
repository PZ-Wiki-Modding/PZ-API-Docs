from typing import Any, Callable, TypedDict, NotRequired, TypeVar, Generic
from pydantic import BaseModel

from project import INDENT
from documentation import DocObject, DocObjectT

DataT = TypeVar("DataT")
class Rule(TypedDict, Generic[DataT]):
    """Type definition for a metadata rule."""
    # access method to retrieve the value from the object
    access_method: NotRequired[Callable[[DataT], tuple[Any, str | None]]]
    """Access method to retrieve the value from the object. Should return the value."""

    # the key to access in the data dictionary
    access_key: NotRequired[str]
    
    # default fallback value. if not provided, then mandatory key
    default: NotRequired[str | None]

    # first arg needs to be Generic[DocObjectT]
    formatter: NotRequired[Callable[[Any, str, Any], str]]
    """Optional formatter function to format the value"""

    # tooltip for the metadata key
    static_tooltip: NotRequired[str]


class Metadata(Generic[DocObjectT]):
    def __init__(self, rule_set: dict[str, Rule[Any]]):
        self.rule_set = rule_set

    def generate(self, obj: DocObjectT, data: dict[str, Any] | BaseModel) -> str:
        """Generate metadata string based on the provided data and rule set."""
        dict_data = dict(data)

        out = ""
        i = 0
        for key, rule in self.rule_set.items():
            # check if exists in data
            access_key = rule.get("access_key", key)
            tooltip = rule.get("static_tooltip", None)
            if "access_method" in rule:
                value, new_tooltip = rule["access_method"](data)
                if new_tooltip is not None:
                    tooltip = new_tooltip

                # if "formatter" in rule:
                #     value = rule["formatter"](obj, key, value)

                if value is None and "default" in rule:
                    value = rule["default"]
                    
                    # skip if default is None, means we just hide it
                    if value is None:
                        continue

            # use access key
            elif access_key in dict_data:
                value = dict_data[access_key]
                # use formatter if provided in ruleset

            # use default if provided in ruleset
            elif "default" in rule:
                value = rule["default"]
                
                # skip if default is None, means we just hide it
                if value is None:
                    continue

            # unexpected behavior: key is mandatory
            else:
                raise ValueError(f"Missing required metadata key: {access_key}")
            
            if "formatter" in rule:
                value = rule["formatter"](obj, key, value)

            out += self.format_metadata(key, value, tooltip) + "\n"
            i += 1

        if i == 0:
            return ""

        return out.rstrip()  # remove trailing newline
    
    @staticmethod
    def format_metadata(key: str, value: str | None, tooltip: str | None = None) -> str:
        """Helper method to format a single metadata key-value pair."""
        value = str(value)
        value = f"{INDENT}".join(value.split('\n'))
        if tooltip is not None:
            return f":{key}: :abbr:`{value} ({tooltip})`\n"
        return f":{key}: {value}\n"
