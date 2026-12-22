# Fastest Run-Length Encoder

![competition](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/hioraeriska/hazel-rle-v3/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/hioraeriska/hazel-rle-v3/reward.svg)

Entry for the make.fun bounty at
https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58

`main.py` reads the single input file and writes its run-length encoding.
It treats the whole line as one big integer and uses byte-parallel
arithmetic to find run starts and capped run lengths, then interleaves
the surviving letters and digits.
