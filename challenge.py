from Crypto.Util.number import getPrime, long_to_bytes, bytes_to_long, inverse
import math
from gmpy2 import next_prime

FLAG = b"<flag_placeholder>"

N = 1224739066083505832163948127595165117494491547047966280754353682582372614853939578146742012948464162229639
e1 = 101681
e2 = 113657
e3 = 72727
e4 = 96461
e5 = 116471

m = bytes_to_long(FLAG)
ct = pow(m, e1, N)
ct = pow(ct, e2, N)
ct = pow(ct, e3, N)
ct = pow(ct, e4, N)
ct = pow(ct, e5, N)


