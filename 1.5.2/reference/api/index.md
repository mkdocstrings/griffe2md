# griffe2md

griffe2md package.

Output API docs to Markdown using Griffe.

Modules:

- **`cli`** –

  Deprecated. Import from `griffe2md` directly.
- **`main`** –

  Deprecated. Import from `griffe2md` directly.
- **`rendering`** –

  Deprecated. Import from `griffe2md` directly.

Classes:

- **`ConfigDict`** –

  Configuration for griffe2md, griffe and mkdocstrings.
- **`Order`** –

  Enumeration for the possible members ordering.

Functions:

- **`do_any`** –

  Check if at least one of the item in the sequence evaluates to true.
- **`do_as_attributes_section`** –

  Build an attributes section from a list of attributes.
- **`do_as_classes_section`** –

  Build a classes section from a list of classes.
- **`do_as_functions_section`** –

  Build a functions section from a list of functions.
- **`do_as_modules_section`** –

  Build a modules section from a list of modules.
- **`do_filter_objects`** –

  Filter a dictionary of objects based on their docstrings.
- **`do_format_attribute`** –

  Format an attribute using Black.
- **`do_format_code`** –

  Format code using Black.
- **`do_format_signature`** –

  Format a signature using Black.
- **`do_heading`** –

  Render a Markdown heading.
- **`do_order_members`** –

  Order members given an ordering method.
- **`do_split_path`** –

  Split object paths for building cross-references.
- **`from_private_package`** –

  Tell if an alias points to an object coming from a corresponding private package.
- **`get_parser`** –

  Return the CLI argument parser.
- **`load_config`** –

  Load the configuration if config file or config entry in pyproject.toml exists.
- **`prepare_context`** –

  Prepare Jinja context.
- **`prepare_env`** –

  Prepare Jinja environment.
- **`render_object_docs`** –

  Render docs for a given object.
- **`render_package_docs`** –

  Render docs for a given package.
- **`write_package_docs`** –

  Write docs for a given package to a file or stdout.

Attributes:

- **`CONFIG_FILE_PATHS`** –

  Paths to default configuration files.
- **`default_config`** (`ConfigDict`) –

  Default configuration values.
- **`order_map`** –

  Order mapping for sorting objects.

## CONFIG\_FILE\_PATHS

```
CONFIG_FILE_PATHS = (
    Path(".config/griffe2md.toml"),
    Path("config/griffe2md.toml"),
    Path("pyproject.toml"),
)
```

Paths to default configuration files.

## default\_config

```
default_config: ConfigDict = {
    "docstring_style": "google",
    "docstring_options": {"ignore_init_summary": True},
    "show_root_heading": True,
    "show_root_full_path": True,
    "show_root_members_full_path": True,
    "show_object_full_path": True,
    "show_category_heading": False,
    "show_if_no_docstring": True,
    "show_signature": True,
    "show_signature_annotations": False,
    "signature_crossrefs": False,
    "separate_signature": True,
    "line_length": 80,
    "merge_init_into_class": True,
    "show_docstring_attributes": True,
    "show_docstring_description": True,
    "show_docstring_examples": True,
    "show_docstring_other_parameters": True,
    "show_docstring_parameters": True,
    "show_docstring_raises": True,
    "show_docstring_receives": True,
    "show_docstring_returns": True,
    "show_docstring_warns": True,
    "show_docstring_yields": True,
    "show_bases": True,
    "show_submodules": True,
    "group_by_category": False,
    "heading_level": 2,
    "members_order": "alphabetical",
    "docstring_section_style": "list",
    "members": None,
    "inherited_members": True,
    "filters": ["!^_"],
    "annotations_path": "brief",
    "preload_modules": None,
    "load_external_modules": False,
    "allow_inspection": True,
    "force_inspection": False,
    "summary": True,
    "show_docstring_classes": True,
    "show_docstring_functions": True,
    "show_docstring_modules": True,
    "extensions": [],
    "search_paths": [],
}
```

Default configuration values.

## order\_map

```
order_map = {
    Order.alphabetical.value: _sort_key_alphabetical,
    Order.source.value: _sort_key_source,
}
```

Order mapping for sorting objects.

## ConfigDict

Bases: `TypedDict`

Configuration for griffe2md, griffe and mkdocstrings.

Attributes:

- **`allow_inspection`** (`bool`) –

  Allow using introspection on modules for which sources aren't available (compiled modules, etc.).
- **`annotations_path`** (`Literal['brief', 'source', 'full']`) –

  The verbosity for annotations path: `brief` (recommended), `source` (as written in the source), or `full`.
- **`docstring_options`** (`DocstringOptions`) –

  Docstring options understood by Griffe. See [docstring parsers](<https://mkdocstrings.github.io/griffe/reference/docstrings/>).
- **`docstring_section_style`** (`Literal['list', 'table']`) –

  The style used to render docstring sections.
- **`docstring_style`** (`Literal['google', 'numpy', 'sphinx', 'auto'] | None`) –

  The style in which docstrings are written: `auto`, `google`, `numpy`, `sphinx`, or `None`.
- **`extensions`** (`list[LoadableExtensionType]`) –

  A list of Griffe extensions to load.
- **`filters`** (`list[str] | list[tuple[Pattern[str], bool]]`) –

  A list of filters.
- **`force_inspection`** (`bool`) –

  Force using introspection on modules even if sources are available.
- **`group_by_category`** (`bool`) –

  Group the object's children by categories: attributes, classes, functions, and modules.
- **`heading_level`** (`int`) –

  The initial heading level to use.
- **`inherited_members`** (`bool | list[str]`) –

  A boolean, or an explicit list of inherited members to render.
- **`line_length`** (`int`) –

  Maximum line length when formatting code/signatures.
- **`load_external_modules`** (`bool`) –

  Whether to always load external modules/packages.
- **`mdformat_extensions`** (`list[str]`) –

  A list of mdformat extensions to enable when formatting Markdown output.
- **`members`** (`list[str] | bool | None`) –

  A boolean, or an explicit list of members to render.
- **`members_order`** (`Literal['alphabetical', 'source']`) –

  The members ordering to use.
- **`merge_init_into_class`** (`bool`) –

  Whether to merge the `__init__` method into the class' signature and docstring.
- **`preload_modules`** (`list[str] | None`) –

  Pre-load modules that are not specified directly in autodoc instructions (`identifier`).
- **`search_paths`** (`list[str]`) –

  A list of paths to search packages into.
- **`separate_signature`** (`bool`) –

  Whether to put the whole signature in a code block below the heading.
- **`show_bases`** (`bool`) –

  Show the base classes of a class.
- **`show_category_heading`** (`bool`) –

  When grouped by categories, show a heading for each category.
- **`show_docstring_attributes`** (`bool`) –

  Whether to display the 'Attributes' section in the object's docstring.
- **`show_docstring_classes`** (`bool`) –

  Whether to display the 'Classes' section in the object's docstring.
- **`show_docstring_description`** (`bool`) –

  Whether to display the textual block (including admonitions) in the object's docstring.
- **`show_docstring_examples`** (`bool`) –

  Whether to display the 'Examples' section in the object's docstring.
- **`show_docstring_functions`** (`bool`) –

  Whether to display the 'Functions' section in the object's docstring.
- **`show_docstring_modules`** (`bool`) –

  Whether to display the 'Modules' section in the object's docstring.
- **`show_docstring_other_parameters`** (`bool`) –

  Whether to display the 'Other Parameters' section in the object's docstring.
- **`show_docstring_parameters`** (`bool`) –

  Whether to display the 'Parameters' section in the object's docstring.
- **`show_docstring_raises`** (`bool`) –

  Whether to display the 'Raises' section in the object's docstring.
- **`show_docstring_receives`** (`bool`) –

  Whether to display the 'Receives' section in the object's docstring.
- **`show_docstring_returns`** (`bool`) –

  Whether to display the 'Returns' section in the object's docstring.
- **`show_docstring_warns`** (`bool`) –

  Whether to display the 'Warns' section in the object's docstring.
- **`show_docstring_yields`** (`bool`) –

  Whether to display the 'Yields' section in the object's docstring.
- **`show_if_no_docstring`** (`bool`) –

  Show the object heading even if it has no docstring or children with docstrings.
- **`show_object_full_path`** (`bool`) –

  Show the full Python path of every object.
- **`show_root_full_path`** (`bool`) –

  Show the full Python path for the root object heading.
- **`show_root_heading`** (`bool`) –

  Show the heading of the object at the root of the documentation tree.
- **`show_root_members_full_path`** (`bool`) –

  Show the full Python path of the root members.
- **`show_signature`** (`bool`) –

  Show methods and functions signatures.
- **`show_signature_annotations`** (`bool`) –

  Show the type annotations in methods and functions signatures.
- **`show_submodules`** (`bool`) –

  When rendering a module, show its submodules recursively.
- **`signature_crossrefs`** (`bool`) –

  Whether to render cross-references for type annotations in signatures.
- **`summary`** (`bool | dict`) –

  Whether to render summaries of modules, classes, functions (methods) and attributes.

### allow\_inspection

```
allow_inspection: bool
```

Allow using introspection on modules for which sources aren't available (compiled modules, etc.).

### annotations\_path

```
annotations_path: Literal['brief', 'source', 'full']
```

The verbosity for annotations path: `brief` (recommended), `source` (as written in the source), or `full`.

### docstring\_options

```
docstring_options: DocstringOptions
```

Docstring options understood by Griffe. See [docstring parsers](<https://mkdocstrings.github.io/griffe/reference/docstrings/>).

### docstring\_section\_style

```
docstring_section_style: Literal['list', 'table']
```

The style used to render docstring sections.

### docstring\_style

```
docstring_style: (
    Literal["google", "numpy", "sphinx", "auto"] | None
)
```

The style in which docstrings are written: `auto`, `google`, `numpy`, `sphinx`, or `None`.

### extensions

```
extensions: list[LoadableExtensionType]
```

A list of Griffe extensions to load.

### filters

```
filters: list[str] | list[tuple[Pattern[str], bool]]
```

A list of filters.

A filter starting with `!` will exclude matching objects instead of including them. The `members` option takes precedence over `filters` (filters will still be applied recursively to lower members in the hierarchy).

### force\_inspection

```
force_inspection: bool
```

Force using introspection on modules even if sources are available.

### group\_by\_category

```
group_by_category: bool
```

Group the object's children by categories: attributes, classes, functions, and modules.

### heading\_level

```
heading_level: int
```

The initial heading level to use.

### inherited\_members

```
inherited_members: bool | list[str]
```

A boolean, or an explicit list of inherited members to render.

If true, select all inherited members, which can then be filtered with `members`. If false or empty list, do not select any inherited member.

### line\_length

```
line_length: int
```

Maximum line length when formatting code/signatures.

### load\_external\_modules

```
load_external_modules: bool
```

Whether to always load external modules/packages.

### mdformat\_extensions

```
mdformat_extensions: list[str]
```

A list of mdformat extensions to enable when formatting Markdown output.

For example, `["tables"]` to enable the `mdformat-tables` extension, which properly handles escaped pipes in table cells. Users are responsible for installing such extensions in the environment.

### members

```
members: list[str] | bool | None
```

A boolean, or an explicit list of members to render.

If true, select all members without further filtering. If false or empty list, do not render members. If none, select all members and apply further filtering with filters and docstrings.

### members\_order

```
members_order: Literal['alphabetical', 'source']
```

The members ordering to use.

- `alphabetical`: order members alphabetically;
- `source`: order members as they appear in the source file.

### merge\_init\_into\_class

```
merge_init_into_class: bool
```

Whether to merge the `__init__` method into the class' signature and docstring.

### preload\_modules

```
preload_modules: list[str] | None
```

Pre-load modules that are not specified directly in autodoc instructions (`identifier`).

It is useful when you want to render documentation for a particular member of an object, and this member is imported from another package than its parent.

For an imported member to be rendered, you need to add it to the `__all__` attribute of the importing module.

The modules must be listed as an array of strings.

### search\_paths

```
search_paths: list[str]
```

A list of paths to search packages into.

### separate\_signature

```
separate_signature: bool
```

Whether to put the whole signature in a code block below the heading.

If Black or Ruff are installed, the signature is also formatted using them.

### show\_bases

```
show_bases: bool
```

Show the base classes of a class.

### show\_category\_heading

```
show_category_heading: bool
```

When grouped by categories, show a heading for each category.

### show\_docstring\_attributes

```
show_docstring_attributes: bool
```

Whether to display the 'Attributes' section in the object's docstring.

### show\_docstring\_classes

```
show_docstring_classes: bool
```

Whether to display the 'Classes' section in the object's docstring.

### show\_docstring\_description

```
show_docstring_description: bool
```

Whether to display the textual block (including admonitions) in the object's docstring.

### show\_docstring\_examples

```
show_docstring_examples: bool
```

Whether to display the 'Examples' section in the object's docstring.

### show\_docstring\_functions

```
show_docstring_functions: bool
```

Whether to display the 'Functions' section in the object's docstring.

### show\_docstring\_modules

```
show_docstring_modules: bool
```

Whether to display the 'Modules' section in the object's docstring.

### show\_docstring\_other\_parameters

```
show_docstring_other_parameters: bool
```

Whether to display the 'Other Parameters' section in the object's docstring.

### show\_docstring\_parameters

```
show_docstring_parameters: bool
```

Whether to display the 'Parameters' section in the object's docstring.

### show\_docstring\_raises

```
show_docstring_raises: bool
```

Whether to display the 'Raises' section in the object's docstring.

### show\_docstring\_receives

```
show_docstring_receives: bool
```

Whether to display the 'Receives' section in the object's docstring.

### show\_docstring\_returns

```
show_docstring_returns: bool
```

Whether to display the 'Returns' section in the object's docstring.

### show\_docstring\_warns

```
show_docstring_warns: bool
```

Whether to display the 'Warns' section in the object's docstring.

### show\_docstring\_yields

```
show_docstring_yields: bool
```

Whether to display the 'Yields' section in the object's docstring.

### show\_if\_no\_docstring

```
show_if_no_docstring: bool
```

Show the object heading even if it has no docstring or children with docstrings.

### show\_object\_full\_path

```
show_object_full_path: bool
```

Show the full Python path of every object.

### show\_root\_full\_path

```
show_root_full_path: bool
```

Show the full Python path for the root object heading.

### show\_root\_heading

```
show_root_heading: bool
```

Show the heading of the object at the root of the documentation tree.

The root object is the object referenced by the identifier after `:::`.

### show\_root\_members\_full\_path

```
show_root_members_full_path: bool
```

Show the full Python path of the root members.

### show\_signature

```
show_signature: bool
```

Show methods and functions signatures.

### show\_signature\_annotations

```
show_signature_annotations: bool
```

Show the type annotations in methods and functions signatures.

### show\_submodules

```
show_submodules: bool
```

When rendering a module, show its submodules recursively.

### signature\_crossrefs

```
signature_crossrefs: bool
```

Whether to render cross-references for type annotations in signatures.

### summary

```
summary: bool | dict
```

Whether to render summaries of modules, classes, functions (methods) and attributes.

## Order

Bases: `StrEnum`

Enumeration for the possible members ordering.

Attributes:

- **`alphabetical`** –

  Alphabetical order.
- **`source`** –

  Source code order.

### alphabetical

```
alphabetical = 'alphabetical'
```

Alphabetical order.

### source

```
source = 'source'
```

Source code order.

## do\_any

```
do_any(seq: Sequence, attribute: str | None = None) -> bool
```

Check if at least one of the item in the sequence evaluates to true.

The `any` builtin as a filter for Jinja templates.

Parameters:

- ### **`seq`**

  (`Sequence`) –

  An iterable object.
- ### **`attribute`**

  (`str | None`, default: `None` ) –

  The attribute name to use on each object of the iterable.

Returns:

- `bool` –

  A boolean telling if any object of the iterable evaluated to True.

## do\_as\_attributes\_section

```
do_as_attributes_section(
    attributes: Sequence[Attribute],
    *,
    check_public: bool = True,
) -> DocstringSectionAttributes
```

Build an attributes section from a list of attributes.

Parameters:

- ### **`attributes`**

  (`Sequence[Attribute]`) –

  The attributes to build the section from.
- ### **`check_public`**

  (`bool`, default: `True` ) –

  Whether to check if the attribute is public.

Returns:

- `DocstringSectionAttributes` –

  An attributes docstring section.

## do\_as\_classes\_section

```
do_as_classes_section(
    classes: Sequence[Class], *, check_public: bool = True
) -> DocstringSectionClasses
```

Build a classes section from a list of classes.

Parameters:

- ### **`classes`**

  (`Sequence[Class]`) –

  The classes to build the section from.
- ### **`check_public`**

  (`bool`, default: `True` ) –

  Whether to check if the class is public.

Returns:

- `DocstringSectionClasses` –

  A classes docstring section.

## do\_as\_functions\_section

```
do_as_functions_section(
    functions: Sequence[Function],
    *,
    check_public: bool = True,
) -> DocstringSectionFunctions
```

Build a functions section from a list of functions.

Parameters:

- ### **`functions`**

  (`Sequence[Function]`) –

  The functions to build the section from.
- ### **`check_public`**

  (`bool`, default: `True` ) –

  Whether to check if the function is public.

Returns:

- `DocstringSectionFunctions` –

  A functions docstring section.

## do\_as\_modules\_section

```
do_as_modules_section(
    modules: Sequence[Module], *, check_public: bool = True
) -> DocstringSectionModules
```

Build a modules section from a list of modules.

Parameters:

- ### **`modules`**

  (`Sequence[Module]`) –

  The modules to build the section from.
- ### **`check_public`**

  (`bool`, default: `True` ) –

  Whether to check if the module is public.

Returns:

- `DocstringSectionModules` –

  A modules docstring section.

## do\_filter\_objects

```
do_filter_objects(
    objects_dictionary: dict[str, Object | Alias],
    *,
    filters: Sequence[tuple[Pattern, bool]] | None = None,
    members_list: bool | list[str] | None = None,
    inherited_members: bool | list[str] = False,
    keep_no_docstrings: bool = True,
) -> list[Object | Alias]
```

Filter a dictionary of objects based on their docstrings.

Parameters:

- ### **`objects_dictionary`**

  (`dict[str, Object | Alias]`) –

  The dictionary of objects.
- ### **`filters`**

  (`Sequence[tuple[Pattern, bool]] | None`, default: `None` ) –

  Filters to apply, based on members' names. Each element is a tuple: a pattern, and a boolean indicating whether to reject the object if the pattern matches.
- ### **`members_list`**

  (`bool | list[str] | None`, default: `None` ) –

  An optional, explicit list of members to keep. When given and empty, return an empty list. When given and not empty, ignore filters and docstrings presence/absence.
- ### **`inherited_members`**

  (`bool | list[str]`, default: `False` ) –

  Whether to keep inherited members or exclude them.
- ### **`keep_no_docstrings`**

  (`bool`, default: `True` ) –

  Whether to keep objects with no/empty docstrings (recursive check).

Returns:

- `list[Object | Alias]` –

  A list of objects.

## do\_format\_attribute

```
do_format_attribute(
    context: Context,
    attribute_path: Markup,
    attribute: Attribute,
    line_length: int,
    *,
    crossrefs: bool = False,
) -> str
```

Format an attribute using Black.

Parameters:

- ### **`context`**

  (`Context`) –

  Jinja context, passed automatically.
- ### **`attribute_path`**

  (`Markup`) –

  The path of the callable we render the signature of.
- ### **`attribute`**

  (`Attribute`) –

  The attribute we render the signature of.
- ### **`line_length`**

  (`int`) –

  The line length to give to Black.
- ### **`crossrefs`**

  (`bool`, default: `False` ) –

  Whether to cross-reference types in the signature.

Returns:

- `str` –

  The same code, formatted.

## do\_format\_code

```
do_format_code(code: str, line_length: int) -> str
```

Format code using Black.

Parameters:

- ### **`code`**

  (`str`) –

  The code to format.
- ### **`line_length`**

  (`int`) –

  The line length to give to Black.

Returns:

- `str` –

  The same code, formatted.

## do\_format\_signature

```
do_format_signature(
    context: Context,
    callable_path: Markup,
    function: Function,
    line_length: int,
    *,
    annotations: bool | None = None,
    crossrefs: bool = False,
) -> str
```

Format a signature using Black.

Parameters:

- ### **`context`**

  (`Context`) –

  Jinja context, passed automatically.
- ### **`callable_path`**

  (`Markup`) –

  The path of the callable we render the signature of.
- ### **`function`**

  (`Function`) –

  The function we render the signature of.
- ### **`line_length`**

  (`int`) –

  The line length to give to Black.
- ### **`annotations`**

  (`bool | None`, default: `None` ) –

  Whether to show type annotations.
- ### **`crossrefs`**

  (`bool`, default: `False` ) –

  Whether to cross-reference types in the signature.

Returns:

- `str` –

  The same code, formatted.

## do\_heading

```
do_heading(content: str, heading_level: int) -> str
```

Render a Markdown heading.

## do\_order\_members

```
do_order_members(
    members: Sequence[Object | Alias],
    order: Order,
    members_list: bool | list[str] | None,
) -> Sequence[Object | Alias]
```

Order members given an ordering method.

Parameters:

- ### **`members`**

  (`Sequence[Object | Alias]`) –

  The members to order.
- ### **`order`**

  (`Order`) –

  The ordering method.
- ### **`members_list`**

  (`bool | list[str] | None`) –

  An optional member list (manual ordering).

Returns:

- `Sequence[Object | Alias]` –

  The same members, ordered.

## do\_split\_path

```
do_split_path(
    path: str, full_path: str
) -> list[tuple[str, str]]
```

Split object paths for building cross-references.

Parameters:

- ### **`path`**

  (`str`) –

  The path to split.

Returns:

- `list[tuple[str, str]]` –

  A list of pairs (title, full path).

## from\_private\_package

```
from_private_package(obj: Object | Alias) -> bool
```

Tell if an alias points to an object coming from a corresponding private package.

For example, return true for an alias in package `ast` pointing at an object in package `_ast`.

Parameters:

- ### **`obj`**

  (`Object | Alias`) –

  The object (alias) to check.

Returns:

- `bool` –

  True or false.

## get\_parser

```
get_parser() -> ArgumentParser
```

Return the CLI argument parser.

Returns:

- `ArgumentParser` –

  An argparse parser.

## load\_config

```
load_config() -> ConfigDict | None
```

Load the configuration if config file or config entry in pyproject.toml exists.

If neither config file was found or pyproject.toml file doesn't have a `[tool.griffe2md]` section, None is returned.

## prepare\_context

```
prepare_context(
    obj: Object, config: ConfigDict | None = None
) -> dict
```

Prepare Jinja context.

Parameters:

- ### **`obj`**

  (`Object`) –

  A Griffe object.
- ### **`config`**

  (`ConfigDict | None`, default: `None` ) –

  The configuration options.

Returns:

- `dict` –

  The Jinja context.

## prepare\_env

```
prepare_env(env: Environment | None = None) -> Environment
```

Prepare Jinja environment.

Parameters:

- ### **`env`**

  (`Environment | None`, default: `None` ) –

  A Jinja environment.

Returns:

- `Environment` –

  The Jinja environment.

## render\_object\_docs

```
render_object_docs(
    obj: Object,
    config: ConfigDict | None = None,
    *,
    format_md: bool = False,
) -> str
```

Render docs for a given object.

Parameters:

- ### **`obj`**

  (`Object`) –

  The Griffe object to render docs for.
- ### **`config`**

  (`ConfigDict | None`, default: `None` ) –

  The rendering configuration.
- ### **`format_md`**

  (`bool`, default: `False` ) –

  Whether to format the resulting Markdown.

> [!WARNING]
>
> When using this function programmatically, options such as `docstring_style` and `docstring_options` must be passed to the Griffe loader so that they are correctly set when loading data. Check [`griffe.GriffeLoader`](<https://mkdocstrings.github.io/griffe/reference/api/loaders/#griffe.GriffeLoader>) for more information.

Returns:

- `str` –

  Markdown.

## render\_package\_docs

```
render_package_docs(
    package: str,
    config: ConfigDict | None = None,
    *,
    format_md: bool = False,
) -> str
```

Render docs for a given package.

Parameters:

- ### **`package`**

  (`str`) –

  The package (name) to render docs for.
- ### **`config`**

  (`ConfigDict | None`, default: `None` ) –

  The rendering configuration.
- ### **`format_md`**

  (`bool`, default: `False` ) –

  Whether to format the resulting Markdown.

Returns:

- `str` –

  Markdown.

## write\_package\_docs

```
write_package_docs(
    package: str,
    config: ConfigDict | None = None,
    output: IO | str | None = None,
    *,
    format_md: bool = False,
) -> None
```

Write docs for a given package to a file or stdout.

Parameters:

- ### **`package`**

  (`str`) –

  The package to render docs for.
- ### **`config`**

  (`ConfigDict | None`, default: `None` ) –

  The rendering configuration.
- ### **`output`**

  (`IO | str | None`, default: `None` ) –

  The file to write to.
- ### **`format_md`**

  (`bool`, default: `False` ) –

  Whether to format the resulting Markdown.
