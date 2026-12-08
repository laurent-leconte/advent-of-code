from math import isqrt

def generate_password(seed, pw_start, pw_len):
    i = 0
    while True:
        appendix = seed[i:2*i + 1]
        seed = seed + appendix[::-1]
        # print(i, appendix, seed)
        i += 1
        if len(seed) >= pw_start + pw_len:
            return seed[pw_start-1:pw_start+pw_len-1]

def smart_generate(seed, pw_start, pw_len):
    l = len(seed)
    def char_at(n):
        while n >= l:
            m = n - l
            i = (isqrt(8 * m + 1) - 1) // 2
            j = m - i * (i + 1) // 2   # 0 <= j <= i
            n = 2 * i - j
        return seed[n]
    
    return "".join([char_at(idx) for idx in range(pw_start - 1, pw_start + pw_len - 1)])


if __name__ == '__main__':
    seed = "cwnfmhvt"
    pw_start = 1347
    pw_len = 16
    
    # print(generate_password(seed, pw_start, pw_len))
    print("Part 1:", smart_generate(seed, pw_start, pw_len))
    print("Part 2:", smart_generate(seed, pw_start + 10**14, pw_len))