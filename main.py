import os, glob, sys
sys.set_int_max_str_digits(100000)
def main():
    files = glob.glob('/input/*.in')
    if not files:
        return
    src = files[0]
    with open(src, 'rb') as f:
        data = f.read()
    # parity from last digit: odd (possibly 1000-digit) ints never parsed;
    # generator + local int binding keeps the hot loop tight
    _int = int
    total = sum(x * x for x in map(_int, (t for t in data.split() if not t[-1] & 1)))
    os.makedirs('/output', exist_ok=True)
    out = '/output/' + os.path.basename(src)[:-3] + '.out'
    with open(out, 'w') as f:
        f.write(str(total) + '\n')
if __name__ == '__main__':
    main()
