## Target of This File

// todo

### Name Giving Standard

- **file**: Capitalize the first letter of each word; use continuous, camel-case naming convention.
- **directory**: Snake case, entirely in lowercase; if there is a suffix, capitalize the first letter of the suffix and separate the main part from the suffix with a dot.

### Component Universal Structure

`docs` is optional.

`.Sc` stands for Smart Contract. Inside are project codes for various smart contract languages. Such as `ethere`

`.Zkt` stands for Zero-knowledge Target. Inside are project codes for various zkvm languages. 

```
xxx.Component\
  - docs\
  - xxx.Sc\
  - xxx.Zkt\
  - README.md
  - Component.json
  - Iface.json
  - LICENSE
```

### Repo Root Structure

`type_alias` stores mappings for various language types as well as declarations for non-business code. Checker will use it to check 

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
docs\
README.md
LICENSE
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

`xxxAlias.json` declares version code, type match, and non-business code.

``` json
{}
```
