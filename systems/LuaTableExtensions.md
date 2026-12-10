# LuaTableExtensions (`table`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `table.contains(table, [value])` | containsValue | ✅ | ✅ |  |
| `table.count(table)` | count | ✅ | ✅ |  |
| `table.create(arraySizeHint, nodeSizeHint)` | table | ✅ | ✅ |  |
| `table.freeze(table)` | frozen | ✅ | ✅ |  |
| `table.getcountinfo(table)` | numEntries, numPositiveIntegerKeys, maxPositiveIntegerKey | ✅ | ✅ |  |
| `table.indexof(table, [value])` | index | ✅ | ✅ |  |
| `table.isempty(table)` | empty | ✅ | ✅ |  |
| `table.isfrozen(table)` | frozen | ✅ | ✅ |  |
| `table.keys(table)` | keys | ✅ | ✅ |  |
| `table.removeunordered(table, [index])` | value | ✅ | ✅ |  |
| `table.removevalue(table, [value])` | removedCount | ✅ | ✅ |  |
| `table.values(table)` | values | ✅ | ✅ |  |

### Signatures

#### table.contains
> Returns true if any value in the table compares equal to the specified value.
```lua
table.contains(table: table, value: any?) -> containsValue: bool
```
Flags: secret args only when untainted

#### table.count
> Returns the number of entries in the table.
```lua
table.count(table: table) -> count: number
```
Flags: secret args only when untainted

#### table.create
> Creates an empty table with storage preallocated for the specified number of array and non-array entries.
```lua
table.create(arraySizeHint: number, nodeSizeHint: number) -> table: table
```
Flags: secret args only when untainted

#### table.freeze
> Marks a supplied table as frozen, preventing any modifications to its contents, or replacement of its metatable. If the table has a pre-existing metatable with a '__newindex' table or function, assignments will pass through without raising errors. For tainted code, only tables created by the same addon making this function call are permitted to be frozen.
```lua
table.freeze(table: table) -> frozen: table
```
Flags: secret args only when untainted

#### table.getcountinfo
> Returns detailed information about the number and distribution of entries in the table.
```lua
table.getcountinfo(table: table) -> numEntries: number, numPositiveIntegerKeys: number, maxPositiveIntegerKey: number
```
Flags: secret args only when untainted

#### table.indexof
> Returns the first integer index whose value compares equal to the specified value, searching consecutively from index 1 until the first nil value.
```lua
table.indexof(table: table, value: any?) -> index: number?
```
Flags: secret args only when untainted

#### table.isempty
> Returns true if the table contains no entries.
```lua
table.isempty(table: table) -> empty: bool
```
Flags: secret args only when untainted

#### table.isfrozen
> Returns true if a table has been marked as frozen.
```lua
table.isfrozen(table: table) -> frozen: bool
```
Flags: secret args only when untainted

#### table.keys
> Returns an array containing the keys of the specified table.
```lua
table.keys(table: table) -> keys: any
```
Flags: secret args only when untainted

#### table.removeunordered
> Removes the value at the specified integer index by replacing it with the last value in the array and shortening the array by one element. The order of values in the array is not preserved.
```lua
table.removeunordered(table: table, index: number?) -> value: any?
```
Flags: secret args only when untainted

#### table.removevalue
> Removes all values equal to the specified value from the array portion of a table.
```lua
table.removevalue(table: table, value: any?) -> removedCount: number
```
Flags: secret args only when untainted

#### table.values
> Returns an array containing the values of the specified table.
```lua
table.values(table: table) -> values: any
```
Flags: secret args only when untainted

