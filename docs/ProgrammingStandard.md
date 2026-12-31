## Target of This File

This document is intended to help contributors provide content that is clear and adheres to the established standards.

### Name Giving Standard

- **file**: Capitalize the first letter of each word; use continuous, camel-case naming convention. Such as "Component.json".
- **directory**: Snake case, entirely in lowercase; if there is a suffix, capitalize the first letter of the suffix and separate the main part from the suffix with a dot. Such as "ethereum_solidity.Sc".

### Component Universal Structure

`docs` is optional.

`iface` declares the universal interface of the Component.

`.Sc` stands for Smart Contract. Inside are serveral project codes for various smart contract languages. Such as `ethereum_solidity.Sc`.

`.Zkt` stands for Zero-knowledge Target. Inside are serveral project codes for various zkvm languages. Such as `sp1_zkvm.Zkt`.

```
xxx.Component\
  - docs\
  - iface\
    - xxxIface.yaml
  - xxx.Sc\
    - project0\
      - dependecies_type.Alias\
        - xxxAlias.toml
  - xxx.Zkt\
    - project0\
      - dependecies_type.Alias\
        - xxxAlias.toml
  - README.md
  - Component.toml
  - LICENSE
```

### Repo Root Structure

`type_alias` stores mappings for various language types as well as declarations for non-business code. Checker will use it to check interface invalidity.

`docs` is optional.

```
xxx.Component\
type_alias\
  - smart_contract\
    SuiMoveAlias.toml
    EthereumSolidityAlias.toml
    SolanaAnchorAlias.toml
  - zk_target\
    JoltZkvmAlias.toml
    SP1ZkvmAlias.toml
docs\
README.md
LICENSE
```

### Component.toml Structure

`Component.toml` stores key information of the component meta data to AFI.

Here comes example file:

``` toml
[component]
name = "voting"
version = "0.0.1"
authors = ["gcpunk"]

[dependencies]
individual = "0.0.1"
```

### xxxIface.yaml Structure

`xxxIface.yaml` declares the Component iface requirement.

Here comes example file:

``` yaml
contract:
  name: Voting
  version: "0.0.1"
  description: General Proposal Voting: Create proposals, cast votes, and settle according to the rules.

state:
  - name: proposalId
    type: string
    description: Unique Proposal Identifier
  - name: creator
    type: address
  - name: title
    type: string
  - name: options
    type: list<string>
    description: List of options, such as ["yes", "no", "abstain"]
  - name: votes
    type: map<string, decimal>
    description: Cumulative vote counts for each option
  - name: status
    type: enum
    values: [Open, Closed, Passed, Rejected]
  - name: deadline
    type: timestamp
    description: Voting Deadline

methods:
  - name: createProposal
    description: Create a voting proposal
    inputs:
      - name: proposalId
        type: string
        required: true
      - name: title
        type: string
        required: true
      - name: options
        type: list<string>
        required: true
      - name: deadline
        type: timestamp
        required: true
    outputs:
      - name: proposal
        type: Proposal

  - name: vote
    description: Cast a vote on the proposal
    inputs:
      - name: proposalId
        type: string
        required: true
      - name: option
        type: string
        required: true
      - name: weight
        type: decimal
        required: true
    outputs: []

  - name: close
    description: Close voting and settle according to the rules
    inputs:
      - name: proposalId
        type: string
        required: true
    outputs:
      - name: result
        type: enum
        values: [Passed, Rejected]

events:
  - name: ProposalCreated
    fields: [proposalId, creator, title, deadline]
  - name: Voted
    fields: [proposalId, voter, option, weight]
  - name: ProposalClosed
    fields: [proposalId, result]
```

### xxxAlias.toml Structure

`xxxAlias.toml` declares version code, type match, and non-business code.

Here comes example `SuiMoveAlias.toml`:

``` toml
# ============================================================
# Section 1: Non-business / execution-layer symbols
# ============================================================
# These symbols belong to the execution environment rather than
# to the business contract. Tooling may filter or ignore them
# when extracting a language-agnostic business interface.

[non_business]
# Transaction context and object primitives
tx_context = ["sui::tx_context::TxContext", "&mut TxContext"]
uid = ["sui::object::UID", "UID"]
object_creation = ["sui::object::new", "object::new"]
object_borrow = ["sui::object::borrow_id", "sui::object::uid_to_inner"]

# Transfer and storage operations (execution actions, not business state changes)
transfer = [
    "sui::transfer::transfer",
    "sui::transfer::public_transfer",
    "sui::transfer::share_object",
    "sui::transfer::public_share_object",
    "sui::transfer::freeze_object",
    "sui::transfer::public_freeze_object",
]

# Event emission (notification mechanism, not business state)
event_emit = ["sui::event::emit"]

# Ability modifiers (Move resource semantics, not cross-language business contract)
abilities = ["copy", "drop", "store", "key"]

# Visibility and entry modifiers
visibility = ["public", "public(package)", "entry"]

# Execution-environment resources
clock = ["sui::clock::Clock", "&Clock"]
random = ["sui::random::Random", "&Random"]

# Dynamic fields and collections (storage implementation details;
# business interfaces should express these as list/map abstractions)
dynamic_fields = ["sui::dynamic_field", "sui::dynamic_object_field"]
collections = [
    "sui::vec_map",
    "sui::vec_set",
    "sui::table",
    "sui::linked_table",
    "sui::bag",
    "sui::object_table",
    "sui::object_bag",
]

# Serialization and encoding (transport-layer details)
bcs = ["sui::bcs", "sui::hex"]

# Runtime type reflection (execution-layer utility, not a business type)
type_reflection = ["std::type_name::TypeName", "std::type_name"]


# ============================================================
# Section 2: Sui Move type -> abstract type mapping
# ============================================================
# Left-hand sides MUST use fully qualified Move paths, never
# imported short names. Right-hand sides use Rust-style naming
# only: primitives are lowercase, composite types are PascalCase,
# and generic parameters are preserved as <T>.

[type_mapping]
# Native integer types (Move has no signed integers)
"u8"   = "u8"
"u16"  = "u16"
"u32"  = "u32"
"u64"  = "u64"
"u128" = "u128"
"u256" = "u256"

# Native boolean and address
"bool"    = "bool"
"address" = "Address"

# Standard-library strings
"std::string::String" = "String"
"std::ascii::String"  = "String"

# Container types
"std::vector::Vector" = "Vec<T>"
"std::option::Option" = "Option<T>"

# Fixed-point types from the Sui standard library
"std::uq32_32" = "Fixed32"
"std::uq64_64" = "Fixed64"

# Object identifiers
"sui::object::ID"  = "ObjectId"
"sui::object::UID" = "ObjectId"  # Abstracted as an object identifier

# Asset types
"sui::balance::Balance" = "Balance<T>"
"sui::coin::Coin"       = "Coin<T>"
"sui::sui::SUI"         = "Coin<SUI>"

# Type reflection (only if the abstraction layer preserves it)
"std::type_name::TypeName" = "TypeName"


# ============================================================
# Section 3: Applicable versions and framework context
# ============================================================
[version]
# Move language edition (matches the edition field in Move.toml)
move_edition = "2024"

# Version of this alias-mapping schema itself
schema_version = "0.0.3"

# Sui Framework versions for which this mapping is validated
sui_framework_compat = ">=1.45"

# Optional hint: Sui CLI version used when generating this mapping.
# Informational only; not a hard constraint.
sui_cli_version_hint = "1.86"
```

Here comes example `dependecies_type.Alias\IntegerMateAlias.toml` for Sui Move:

``` toml
# ============================================================
# IntegerMateAlias.toml
# Type alias mapping for the IntegerMate dependency (Cetus Protocol)
# ============================================================



# ------------------------------------------------------------
# Section 1: Non-business / execution-layer symbols
# ------------------------------------------------------------
# Symbols from IntegerMate that belong to the execution
# environment rather than the business contract. Tooling
# should filter these when extracting a language-agnostic
# interface.
#
# IntegerMate is a pure math library: it has no object,
# transfer, event, or TxContext dependencies. The only
# non-business surface is the module structure itself
# (function-level math helpers), which is not expressible
# as type aliases. This section is intentionally minimal.

[non_business]
# Module-level math helper namespaces (no public types to map;
# listed here so tooling can recognize and skip them)
math_modules = [
    "integer_mate::math_u64",
    "integer_mate::math_u128",
    "integer_mate::math_u256",
    "integer_mate::full_math_u64",
    "integer_mate::full_math_u128",
]


# ------------------------------------------------------------
# Section 2: Type mapping
# ------------------------------------------------------------
# Maps fully qualified IntegerMate Move types to abstract
# Rust-style type names.
#
# IntegerMate exports three signed-integer structs:
#   integer_mate::i32::I32
#   integer_mate::i64::I64
#   integer_mate::i128::I128
# The math_u64 / math_u128 / math_u256 / full_math_* modules
# export pure functions only and do not define public types,
# so they have no entries here.
#
# Note on module address: IntegerMate is published under a
# package address (not a named address visible in source).
# The abstract mapping drops the address prefix because the
# business semantics of a signed integer do not depend on
# where the module is deployed.

[type_mapping]
"integer_mate::i32::I32"   = "I32"
"integer_mate::i64::I64"   = "I64"
"integer_mate::i128::I128" = "I128"


# ------------------------------------------------------------
# Section 3: Version and dependency context
# ------------------------------------------------------------
# Declares the Move edition, the exact dependency pin, and
# the schema version of this mapping file.

[version]
# Move language edition
move_edition = "2024"

# Schema version of this alias-mapping file itself
schema_version = "0.1.0"

# Dependency declaration (must match the consuming package's
# Move.toml entry exactly)
dependency_name = { git = "https://github.com/CetusProtocol/integer-mate.git", subdir = "sui", rev = "testnet-v1.23.1", override = true }
```