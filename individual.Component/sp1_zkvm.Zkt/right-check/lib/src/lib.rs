use alloy_sol_types::sol;

sol! {
    /// The public values encoded as a struct that can be easily deserialized inside Solidity.
    struct PublicValuesStruct {
        uint32 a;
        uint32 b;
        uint32 n;
    }
}

pub fn simple_op(mut a: u32, b: u32) -> u32 {
    for _ in 1..b {
        a *= b;
    }
    a
}
