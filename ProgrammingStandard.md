## Target of This File

// todo

### Name Giving Standard

- **file**: Capitalize the first letter of each word; use continuous, camel-case naming convention.
- **directory**: Snake case, entirely in lowercase; if there is a suffix, capitalize the first letter of the suffix and separate the main part from the suffix with a dot.

### Component Universal Structure

```
xxx.Component\
  - xxx.sc\
  - xxx.zkt\
  - README.md
  - Component.json
  - Iface.json
```

### Repo Root Structure

```
xxx.Component\
type_alias\
  - smart_contract\
    SuiMoveAlias.json
    EthereumSolidityAlias.json
    SolanaAnchorAlias.json
  - zk_target\
    JoltZkvmAlias.json
    SP1ZkvmAlias.json
README.md
```

### Component.json Structure

`Component.json` stores key information of the component meta data to AFI.

``` json
{}
```

### Iface.json Structure

`Iface.json` declares the Component iface requirement.

``` json
{}
```

### xxxAlias.json Structure

``` json
{}
```
