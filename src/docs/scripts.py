if __name__ == "__main__":
    raise ImportError("This module is not intended to be run directly. Please import it from the main script.")

import json
from pathlib import Path
from typing import get_args

from pz_scripts_data.schema import (
    ScriptsBlocksFile, ScriptsBlock, 
    ParameterTypeUnion, ParameterType, ArrayParameterType,
    StringType, FloatType, BooleanType, IntegerType,
    ScalarParameterType, BlockParameterType, ObjectParameterType,
    BlockID, ParameterDefinition
)

from documentation import (
    Documentation, make_toc_tree,
    DocObject,
    code_value_formatter, list_formatter, code_list_formatter,
    TOC_TITLE
)
from project import PROJECT_ROOT, sanitize_description, DOC_LINK
from utility.metadata import Metadata, Rule
from utility.rst import Headers, Attribute, make_ref_label


## DEFINITIONS

TOC_DESCRIPTION = """
This section provides detailed documentation for all available `script <https://pzwiki.net/wiki/Scripts>`_ blocks.
"""

TOC_INSTRUCTIONS = f"""
Each script block has its own documentation page. These will each contain metadata about the block (soft overides, is variant etc), a description and a few sections:

* Explaining the block's hierarchy in relation to other blocks (parents, children, mandatory children)
* About the block's ID
* A list of all parameters

A variant block means it is a block that will have completely different behavior from the original block and other variants based on conditions. These conditions are usually the ID of the block.

Each parameter will contain the following information based on what is provided by the game and the currently documented data from `pz-scripts-data <https://github.com/PZ-Wiki-Modding/pz-scripts-data>`_:

* The type of the parameter, which can be a simple type (string, number, boolean), a block type (which will link to the block's documentation), an array type (with a separator), or an object type (with key and value types, and separators)
* If the parameter is deprecated or not
* If the parameter is required or not
* If the parameter can be empty or not
* The default value of the parameter, if any
* The minimum and maximum values of the parameter, if any
* A list of allowed values for the parameter, if any

The type will always be provided, and if not yet documented it will show as `Unknown`. The other ones may not be provided due to a lack of information or these simply don't exist for the parameter.
"""

TOC_CONTRIBUTING = """
You can contribute to this documentation by editing the `pz-scripts-data <https://github.com/PZ-Wiki-Modding/pz-scripts-data>`_ repository. You can read more about it `here <https://github.com/PZ-Wiki-Modding/pz-scripts-data/blob/main/CONTRIBUTING.md>`_.
"""

ROOT_FILES_DESCRIPTION = """
Root files are the base files that contain the script block and their parameters. Different script blocks go in different root files, which are listed below. They are handled similarly to other script blocks to them following similar behavior:

* children blocks
* parameters (in some cases)

They are your starting point for creating your own script blocks. The pattern values are used as validators for a root file path and are partial indicators of where the root file is located in the game or mod files but the description will usually contain better detail about its expected location.
"""

## UTILITY

def _sanitize_id(block_name: str) -> str:
    """Get the documentation page name for a block."""
    l = block_name.lower()
    return l.replace(' ', '-')

def _is_block(block_name: str, source_obj: "ScriptsDocObject") -> "ScriptsDocObject | None":
    """Check if a block is a valid script block."""
    for obj in source_obj.doc.objects:
        if obj.data is not None and obj.data.get_name() == block_name:
            return obj
    return None

def _get_block_label(block_name: str) -> str:
    """Get the label for a block."""
    return f"scripts-{_sanitize_id(block_name)}"

def _get_parameter_label(block_name: str, parameter_name: str) -> str:
    """Get the label for a parameter."""
    return f"{_get_block_label(block_name)}-{_sanitize_id(parameter_name)}"

def _block_link_formatter(obj: "ScriptsDocObject", key: str, other_block_name: str) -> str:
    """Format the block name as a link to its documentation."""
    # this shouldn't be necessary, but just in case
    if not _is_block(other_block_name, obj):
        return code_value_formatter(obj.name, key, other_block_name)
    label = _get_block_label(other_block_name)
    return make_ref_label(other_block_name, label)

def _variant_link_formatter(obj: "ScriptsDocObject", key: str, variant_name: str) -> str:
    """Format the variant as a link to its documentation."""
    if variant_name is None:
        return code_value_formatter(obj.name, key, "None")
    block_name = variant_name
    if not _is_block(block_name, obj):
        return code_value_formatter(obj.name, key, block_name)
    label = _get_block_label(block_name)
    return make_ref_label(block_name, label)

def _block_link_list_formatter(obj: "ScriptsDocObject", key: str, value_list: list) -> str:
    for i, v in enumerate(value_list):
        value_list[i] = _block_link_formatter(obj, key, v)
    return list_formatter(obj, key, value_list)

def _parameter_link_list_formatter(obj: "ScriptsDocObject", key: str, value_list: list) -> str:
    for i, v in enumerate(value_list):
        block_name = obj.data.get_name()
        label = _get_parameter_label(block_name, v)
        value_list[i] = make_ref_label(v, label)
    return list_formatter(obj, key, value_list)

def _variant_list_formatter(obj: "ScriptsDocObject", key: str, variantOf: bool) -> str:
    variants = obj.data.variants
    if not variants:
        raise ValueError(f"Block '{obj.data.get_name()}' has no ID values to check for variants.")
    return _block_link_list_formatter(obj, key, variants)

def _type_formatter(obj: "ScriptsDocObject", key: str, type_data: ParameterTypeUnion) -> str:
    if type_data is None:
        return "unknown"
    if isinstance(type_data, str):
        return type_data

    """Format type information from the parameter type object."""
    main_type = type_data.main
    type_str = main_type
    
    # Add block information
    match type_data:
        case BlockParameterType():
            block_info = type_data.block
            block_name = block_info.name
            full_type = block_info.full_type

            tooltip = "Needs to reference a script block. If 'with module' is specified, you need to reference the full type: module.id"
            type_str = f":abbr:`block ({tooltip})`: {_block_link_formatter(obj, '', block_name)}"
            if full_type:
                type_str += ", with :ref:`scripts-module`"
            # type_str += ")"

        case ArrayParameterType():
            array_info = type_data.array
            array_type = array_info.item_type
            separator = array_info.separator
            type_str = f"array of {array_type}, separator: ``{separator}``"
            min_items = array_info.min_items
            max_items = array_info.max_items
            if min_items is not None and max_items is not None:
                type_str += f" (min: {min_items}, max: {max_items})"
            elif min_items is not None:
                type_str += f" (min: {min_items})"
            elif max_items is not None:
                type_str += f" (max: {max_items})"
        case ObjectParameterType():
            object_info = type_data.object
            key_type = object_info.key_type
            value_type = object_info.value_type
            kv_sep = object_info.key_value_separator
            pairs_sep = object_info.pairs_separator
            object_tooltip = "Key-value association typings type1->type2. For example: 'string:float' is marked as 'string->float'."
            kv_tooltip = "Key-value separator between type1 and type2. For example: 'type1:type2', the kv separator is ':'."
            pairs_tooltip = "Pairs separator between key-value pairs. For example: 'type1:type2;type1:type2', the pairs separator is ';'."
            type_str += f" (:abbr:`key-value types ({object_tooltip})`: {key_type}->{value_type}, :abbr:`kv separator ({kv_tooltip})`: '{kv_sep}', :abbr:`pairs separator ({pairs_tooltip})`: '{pairs_sep}')"

    return type_str

## METADATA

# TODO: change hardcoded keys to direct model field access to have proper typing validation
block_metadata = Metadata({
    "Deprecated":         Rule[ScriptsBlock](access_method=lambda obj: (obj.deprecated, None),    
                                             default=None),
    "Soft Override":      Rule[ScriptsBlock](access_method=lambda obj: (obj.soft_override, None), 
                                             default="Unknown"),
    "Is Root":            Rule[ScriptsBlock](access_method=lambda obj: (obj.is_root or None, None),       
                                             default=None),
    "Is Variant of":      Rule[ScriptsBlock](access_method=lambda obj: (obj.variant is not None and obj.variant.source or None, None), 
                                             default=None, formatter=_variant_link_formatter),
    "No comma":           Rule[ScriptsBlock](access_method=lambda obj: (obj.no_comma, None),      
                                             default=None),
    "Root patterns":      Rule[ScriptsBlock](access_method=lambda obj: (obj.pattern, None),       
                                             default=None, formatter=code_list_formatter),
})

id_metadata = Metadata({
    "Optional":           Rule[BlockID](access_method=lambda obj: (obj.optional, None),        
                                        default="False"),
    "Can have spaces":    Rule[BlockID](access_method=lambda obj: (obj.can_have_space, None),  
                                        default="False"),
    "Allowed ID":         Rule[BlockID](access_method=lambda obj: (obj.values, None),          
                                        default=None, formatter=code_list_formatter),
    "Forbidden ID":       Rule[BlockID](access_method=lambda obj: (obj.forbidden, None),       
                                        default=None, formatter=code_list_formatter),
    "No ID for parents":  Rule[BlockID](access_method=lambda obj: (obj.parents_without, None), 
                                        default=None, formatter=_block_link_list_formatter),
})

def _parameter_type_access(obj: ParameterDefinition) -> tuple[ParameterTypeUnion | None, str | None]:
    data_type = obj.data_type
    if data_type is None:
        return None, "Not yet documented."
    tooltip = None
    match data_type:
        # case BlockParameterType():
        #     tooltip = "Links to another script block."
        case ScalarParameterType():
            main = data_type.main
            t_bool: str = get_args(BooleanType)[0]
            t_float: str = get_args(FloatType)[0]
            t_int: str = get_args(IntegerType)[0]
            if main == t_bool:
                tooltip = "Specifies a boolean value ('true' or 'false') which is case-insensitive."
            elif main == t_float:
                tooltip = "Specifies a decimal number."
            elif main == t_int:
                tooltip = "Specifies an integer value."

    return data_type, tooltip

parameter_metadata = Metadata({
    "Type":               Rule[ParameterDefinition](access_method=_parameter_type_access,
                                                    default="Unknown", formatter=_type_formatter),
    "Deprecated":         Rule[ParameterDefinition](access_method=lambda obj: (obj.deprecated, None),         
                                                    default=None),
    "Is useless":         Rule[ParameterDefinition](access_method=lambda obj: (obj.is_useless or None, None), 
                                                    default=None, static_tooltip="Means that the property is properly parsed but will do nothing."),
    "Required":           Rule[ParameterDefinition](access_method=lambda obj: (obj.required, None),           
                                                    default=None),
    "Allowed duplicates": Rule[ParameterDefinition](access_method=lambda obj: (obj.allowed_duplicate, None),  
                                                    default=None),
    "Can be empty":       Rule[ParameterDefinition](access_method=lambda obj: (obj.can_be_empty, None),       
                                                    default=None),
    "Default":            Rule[ParameterDefinition](access_method=lambda obj: (obj.default_value, None),      
                                                    default=None, formatter=code_value_formatter),
    "Minimum":            Rule[ParameterDefinition](access_method=lambda obj: (obj.minimum, None),            
                                                    default=None, formatter=code_value_formatter),
    "Maximum":            Rule[ParameterDefinition](access_method=lambda obj: (obj.maximum, None),            
                                                    default=None, formatter=code_value_formatter),
    "Allowed values":     Rule[ParameterDefinition](access_method=lambda obj: (obj.values, None),             
                                                    default=None, formatter=code_list_formatter),
    "Incompatible with":  Rule[ParameterDefinition](access_method=lambda obj: (obj.incompatible_with, None),  
                                                    default=None, formatter=_parameter_link_list_formatter),
})

## MAIN SUBCLASS

class ScriptsDocObject(DocObject):
    doc: 'ScriptsDocumentation'
    data: ScriptsBlock
    headerMetadata = block_metadata

    # def sanitize_id(self, name: str) -> str:
    #     # isRoot = self.data.get("isRoot", False)
    #     id = super().sanitize_id(name)
    #     # if isRoot:
    #     #     return id.replace('root-', '')
    #     return id

    def __init__(self, object_type: str, object_data: ScriptsBlock, doc: 'ScriptsDocumentation', source_data: ScriptsBlocksFile) -> None:
        self.name = object_type
        #FIXME: this is not stable across changes to object_type, use manifest of some sort ?
        self.data = object_data
        self.doc = doc
        self.source_data = source_data
        self.id = self.sanitize_id(object_type)

    def get_name(self) -> str:
        return self.data.get_name()

    def get_header(self) -> str:
        """Retrieve the header for a specific object's documentation. This should be a RST header with the object's title and description."""
        description = self.data.description
        if description is None or not description.strip():
            description = "No description provided."
        sanitized_description = sanitize_description(description)
        label = self.get_label()
        name = self.get_name()
        header = Headers.SECTION.make(name, label = label)
        if self.headerMetadata is not None:
            header += self.headerMetadata.generate(self, self.data) + "\n\n"
        header += sanitized_description
        return header

    def get_object_path(self) -> Path:
        """Retrieve the output path for a specific object's documentation."""
        # default output path is the toc path directory with the toc path's stem
        object_out_dir = self.doc.toc_path.parent / self.doc.toc_path.stem
        id = self.id

        isRoot = self.data.is_root
        variant = self.data.variant
        if isRoot:
            object_out_dir = object_out_dir / 'root_files'
            id = id.replace('root-', '')
        elif variant is not None:
            variant_out_path = None
            source = variant.source
            for object in self.doc.objects:
                if object.data is not None and object.data.get_name() == source:
                    variant_out_path = object.get_object_path()
                    break
            if variant_out_path is None:
                raise ValueError(f"Variant parent block '{source}' not found for block '{self.data.get_name()}'.")
            # remove .rst from variant_out_path
            object_out_dir = variant_out_path.parent / variant_out_path.stem
        return object_out_dir / f"{id}.rst"

    def get_object_content(self) -> str:
        """Get the content for a specific script block."""

        # init
        content = "\n"
        name = self.data.get_name()
        isRoot = self.data.is_root

        # make hierarchy section
        parent_blocks: list[str] = self.data.parents.copy()
        children_blocks: list[str] = self.data.children.copy()
        needsChildren: list[str] | None = self.data.needs_children
        if parent_blocks or children_blocks:
            content += Headers.SUBSECTION.make("Hierarchy")

            # valid parent blocks
            if parent_blocks:
                parent_blocks = sorted(parent_blocks, key=lambda x: x.lower())
                content += "This block can be a child of the following blocks:\n\n"
                for parent in parent_blocks:
                    content += f"- {_block_link_formatter(self, '', parent)}\n"
                content += "\n"

            # mandatory children
            if needsChildren is not None:
                # if there are needsChildren, remove them from the children list
                # to avoid duplicates
                children_blocks = sorted([child for child in children_blocks if child not in needsChildren], key=lambda x: x.lower())

                content += "This block requires these following children to be valid:\n\n"
                for child in needsChildren:
                    content += f"- {_block_link_formatter(self, '', child)}\n"

            # children
            if children_blocks:
                content += "This block can have the following child blocks:\n\n"
                for child in children_blocks:
                    content += f"- {_block_link_formatter(self, '', child)}\n"
                content += "\n"

            content += "\n\n"

        # make ID section
        if isRoot == False:
            content += Headers.SUBSECTION.make("ID")
            id_data = self.data.block_id
            if id_data is None:
                content += "This block should have no ID.\n\n\n"
            else:
                content += "This block can have an ID.\n\n"
                content += id_metadata.generate(self, id_data) + "\n\n\n"

        # make variants section
        variants = self.data.variants
        if variants:
            content += Headers.SUBSECTION.make("Variants")
            content += "This block has variants, that is blocks that will have different behavior from this block under certain conditions.\n\n"
            content += Documentation.make_toc_tree(self.doc, [], toc_depth=3, glob=f"{name}/*", title=None)
            content += "\n\n"

        # # generate specific ItemType list for item block
        # if self.data.get_name() == "item":
        #     content += Headers.SUBSECTION.make("ItemType parameters")
        #     content += ITEMTYPE_PARAMETERS_DESCRIPTION.strip()
        #     content += "\n\n"

        #     for itemtype, parameters in self.doc.itemtype_parameters_data.items():
        #         if parameters:
        #             content += Headers.SUBSUBSECTION.make(itemtype)
        #             for parameter in parameters:
        #                 label = _get_parameter_label(name, parameter)
        #                 content += f"- {make_ref_label(parameter, label)}\n"
        #             content += "\n"
        #     content += "\n\n"

        # generate parameter section
        parameters = self.data.parameters
        content += Headers.SUBSECTION.make("Parameters")
        if not parameters:
            content += "This block has no parameters.\n\n"
        else:
            for parameter in parameters.values():
                if parameter.is_from_variant:
                    continue

                # retrieve ref description source or use provided description
                ref_description = parameter.ref_desc
                if ref_description is None:
                    description = parameter.description
                    if description is None:
                        description = "No description provided."
                else:
                    block_name, parameter_name = ref_description.split("/")
                    ref_label = _get_parameter_label(block_name, parameter_name)
                    description = f"See parameter {make_ref_label(parameter_name, ref_label)}."
                sanitized_description = sanitize_description(description)


                # make parameter subsection
                parameter_name = parameter.name
                label = _get_parameter_label(name, parameter_name)
                # content += Headers.SUBSUBSECTION.make(parameter_name, label)
                content += Attribute.make(parameter_name, label)
                content += parameter_metadata.generate(self, parameter) + "\n\n"
                content += sanitized_description + "\n\n"

                seeAlso = parameter.see_also
                if seeAlso is not None:
                    content += "See also:\n\n"
                    for other_parameter in seeAlso:
                        parts = other_parameter.split("/")
                        if len(parts) == 1:
                            other_block_name = name
                            other_parameter_name = parts[0]
                        elif len(parts) == 2:
                            other_block_name, other_parameter_name = parts
                        else:
                            raise ValueError(f"Invalid seeAlso reference '{other_parameter}' for parameter '{parameter_name}' in block '{name}'.")
                        other_label = _get_parameter_label(other_block_name, other_parameter_name)
                        content += f"- {make_ref_label(other_parameter_name, other_label)}\n"
                    content += "\n"

                content += "\n"

        return content


class RootsDocPage(ScriptsDocObject):
    def __init__(self, object_type: str, doc: 'ScriptsDocumentation', source_data: ScriptsBlocksFile) -> None:
        self.name = object_type
        #FIXME: this is not stable across changes to object_type, use manifest of some sort ?
        self.data: None = None # pyright: ignore[reportIncompatibleVariableOverride]
        self.doc = doc
        self.source_data = source_data
        self.id = self.sanitize_id(object_type)

    def get_object_path(self) -> Path:
        """Retrieve the output path for a specific object's documentation."""
        # default output path is the toc path directory with the toc path's stem
        object_out_dir = self.doc.toc_path.parent / self.doc.toc_path.stem
        return object_out_dir / f"root_files.rst"

    def get_label(self) -> str:
        """Retrieve the label for the root files documentation page."""
        return f"{self.doc.doc_type}-root-files-toc"

    def get_header(self) -> str:
        """Retrieve the header for the root files documentation page."""
        title = "Root Files"
        label = self.get_label()
        header = Headers.SECTION.make(title, label=label)
        header += ROOT_FILES_DESCRIPTION.strip()
        return header

    def get_object_content(self) -> str:
        """Get the content for the root files documentation page."""
        out = ""
        out += make_toc_tree([], toc_depth=4, title=None, glob="root_files/*")
        return out



class ScriptsDocumentation(Documentation[ScriptsDocObject]):
    title = "ScriptsDocs"
    doc_type = "scripts"
    # data_path = PROJECT_ROOT / "external" / "pz-scripts-data" / "out" / "scriptsBlocks.json"
    data_path = Path("/home/simon/Documents/Repositories/PZ_Api/pz-scripts-data/out/scriptsBlocks.json")
    roots_data_path = PROJECT_ROOT / "external" / "pz-scripts-data" / "out" / "roots.json"
    itemtype_data_path = PROJECT_ROOT / "external" / "pz-scripts-data" / "out" / "itemParameters.json"

    data: ScriptsBlocksFile
    roots_data: ScriptsBlocksFile

    docObject = ScriptsDocObject
    objects: list[ScriptsDocObject|RootsDocPage] = []

    toc_path = PROJECT_ROOT / "docs" / "source" / "scripts.rst"
    toc_description = TOC_DESCRIPTION
    toc_depth = 4

    def preload_data(self) -> None:
        """Preload the script blocks data from the JSON file."""
        # load scripts blocks data
        assert self.data_path.exists(), f"Data path does not exist: {self.data_path}"
        with open(self.data_path, "r") as f:
            self.data = ScriptsBlocksFile.model_validate(json.load(f)) # pyright: ignore[reportIncompatibleVariableOverride]

        # load other data files
        with open(self.roots_data_path, "r") as f:
            self.roots_data = ScriptsBlocksFile.model_validate(json.load(f))

    def prepare_data(self) -> None:
        """Prepare the script blocks data for documentation generation."""
        # add the root files documentation page first
        self.objects.append(RootsDocPage("root_files", self, self.roots_data))

        # then add roots data
        for root_name, root_data in self.roots_data.items():
            root_obj = self.docObject(root_name, root_data, self, self.roots_data)
            self.objects.append(root_obj)

        # add scripts blocks data
        # super().prepare_data()
        for object_type, object_data in self.data.items():
            obj = self.docObject(object_type, object_data, self, self.data)
            self.objects.append(obj)


    def pre_toc(self) -> None:
        """Prepare the table of contents (TOC) elements."""
        for obj in self.objects:
            if (isinstance(obj, RootsDocPage) 
                or obj.data.is_root
                or obj.data.variant is not None):
                continue

            # get the relative path of the script file to the toc path's parent
            object_file_path = obj.get_object_path().relative_to(self.toc_path.parent)

            # remove .rst part
            object_file_path = object_file_path.parent / object_file_path.stem

            # store
            self.toc_elements.append(object_file_path)

    def make_toc_tree(self, 
                      toc_elements: list[Path], 
                      toc_depth: int | None = 2, 
                      title: str | None = TOC_TITLE, 
                      glob: str | None = None) -> str:
        """Create a TOC string for the script blocks and root files."""

        out = ""
        # out += super().make_toc_tree([], toc_depth, title="Root Files", glob="scripts/roots/*")
        out += super().make_toc_tree([Path("scripts/root_files")], toc_depth, title="Root Files")
        out += "\n\n"

        # we can't use glob "scripts/*" because it would duplicate "Root Files" entry
        # which we add manually in the toc above already so it goes above everything else
        out += super().make_toc_tree(toc_elements, toc_depth)

        return out

    def generate_instructions(self) -> str | None:
        return TOC_INSTRUCTIONS

    def generate_contributing(self) -> str | None:
        return TOC_CONTRIBUTING
