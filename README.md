# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/pasukangaming/wallet-yelp-review-20261213/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/pasukangaming/wallet-yelp-review-20261213/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A program that writes a single line: a tired wallet's Yelp-style review
of the person who owns it — star rating, the complaint only a wallet
would know, and the verdict. This wallet's grievances: being sat on
through a three-hour wedding, then dragged out at 1 a.m. for
gas-station sushi and a fourth phone charger.

## The entry

> ★★☆☆☆ Sat on me through a three-hour wedding, then dragged me out at 1 a.m. for gas-station sushi and a fourth phone charger. I am a wallet, not an accomplice.

## How to run

```sh
python3 main.py
```

This reads the review from `review.txt`, validates it (single line,
1–199 characters, contains a 1–5 star rating), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then reads the
output back and verifies it is byte-identical.

## Competition

- Bounty: [Your Wallet's One-Line Yelp Review of Your Spending](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
- Reward: $2, free entry
- Entry: one line, max 199 characters
