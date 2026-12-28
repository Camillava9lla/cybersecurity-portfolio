# 1.6.1 – Skrapelodd

**Category:** Cryptography  
**Points:** 5  
**Tools:** C, GCC, Source Code Analysis

## Objective

Identify the winning scratch card among 1,000,000 available cards, with enough money to purchase only five.

## Source Code Analysis

<img width="1773" height="914" alt="skrapelodd" src="https://github.com/user-attachments/assets/79610367-b22b-468e-8cdc-d3169f827ab0" />


The website provided access to its source code. Each scratch card was generated using the following seed:

```go
newRNG(printed*batchSize + serial)
```

The seed consisted of three known values:

- `printed`: Unix timestamp displayed on the website.
- `batchSize`: 1,000,000.
- `serial`: The scratch card serial number.

The random number generator was based on `drand48`, a predictable pseudorandom number generator that is not cryptographically secure.

Since all seed components were known, the outcome of each scratch card could be reproduced locally.

## Solution

I used a C program to reproduce the random number generation and iterate through all 1,000,000 possible serial numbers.

The program generated the symbols for each scratch card and identified cards containing at least eight Santa symbols.

The source code is available in [solve.c](solve.c).

I compiled the program using GCC:

```bash
gcc -O2 solve.c -o solve
```

I then executed it using the timestamp displayed on the website:

```bash
./solve <timestamp>
```

The program identified a single winning serial number.

I purchased the corresponding scratch card, recovered the flag and successfully submitted it to the scoreboard.

## Mitigation

A cryptographically secure random number generator, such as `crypto/rand` in Go, should be used instead.

The application should also avoid exposing information that allows users to predict winning outcomes.

## Flag

[FLAG REDACTED]

---

[Back to overview](../../README.md)
