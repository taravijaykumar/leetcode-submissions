class Solution:
    def bitwiseComplement(self, n: int) -> int:
        bin_str = f'{n:b}'
        bin_opp = ''.join(['1' if c == '0' else '0' for c in bin_str])
        return int(bin_opp, 2)