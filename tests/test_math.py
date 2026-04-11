import algolib_py.combinatorics

import atcoder.modint
import hypothesis
import hypothesis.strategies as hyp_st

import math


@hypothesis.given(
    hyp_st.lists(
        hyp_st.tuples(hyp_st.integers(0, 20), hyp_st.integers(0, 20)), max_size=10
    )
)
def test_binomial_coefficient_matches_std(inputs: list[tuple[int, int]]):
    with atcoder.modint.ModContext(998244353):
        binomial_coefficient = algolib_py.combinatorics.ModBinomialCoefficient(0, 0)
        for n, k in inputs:
            binomial_coefficient.move_to(n, k)
            assert (
                binomial_coefficient.value.val()
                == atcoder.modint.Modint(math.comb(n, k)).val()
            )
