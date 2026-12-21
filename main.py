import os, glob, sys
sys.set_int_max_str_digits(100000)
def main():
    files = glob.glob('/input/*.in')
    if not files:
        return
    src = files[0]
    with open(src, 'rb') as f:
        data = f.read()
    total = 0
    for tok in data.split():
        # parity from last digit: skip parsing odd (possibly 1000-digit) ints
        if tok[-1] & 1 == 0:  # ASCII '0'..'9': even digit <=> low bit 0
            x = int(tok)
            total += x * x
    os.makedirs('/output', exist_ok=True)
    out = '/output/' + os.path.basename(src)[:-3] + '.out'
    with open(out, 'w') as f:
        f.write(str(total) + '\n')
if __name__ == '__main__':
    main()
