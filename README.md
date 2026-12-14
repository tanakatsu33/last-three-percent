# Last Three Percent

[![Live on make.fun](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![Rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/tanakatsu33/last-three-percent/rank.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![Reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/tanakatsu33/last-three-percent/reward.svg)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

Welcome! This is a tiny entry for the make.fun writing bounty
**What Your Phone Battery Really Thinks of You**.

Your phone battery has seen everything: the late-night scrolling, the
refreshing, the hoping. At 3 percent, with nothing left to lose, it finally
says what it has been thinking. This project gives it exactly one line to do so.

## Running it

You need Python 3 and nothing else.

```sh
python3 main.py
```

The program writes the entry as UTF-8 text (with no trailing newline) to
`entry.txt` inside the output directory, creating the directory if needed.
By default that is `/output`; set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat ./output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
