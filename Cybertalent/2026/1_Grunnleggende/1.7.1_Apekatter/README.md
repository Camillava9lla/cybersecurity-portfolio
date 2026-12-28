# 1.7.1 – Apekatter

**Category:** Encoding  
**Points:** 5  
**Tools:** Browser Developer Tools, JavaScript

## Objective

Identify and decode a hidden message from a website displaying a continuously changing sequence of monkey emojis.

## Initial Analysis

The website displayed different monkey emojis at regular intervals.

By examining the page source using Browser Developer Tools, I identified an endpoint called `pullmonkey`, which returned the current emoji together with a tick number and timing information.

I used JavaScript in the browser console to collect the responses while avoiding duplicate tick values.

```javascript
window.aper = [];
let last = null;

(async function collect() {
    const d = await (
        await fetch("pullmonkey", {cache: "no-store"})
    ).json();

    if (d.tick !== last) {
        last = d.tick;
        aper.push(d);
    }

    setTimeout(collect, d.next_ms + 20);
})();
```

## Pattern Analysis

After collecting the sequence, I examined the different symbols and their distribution.

<img width="2045" height="1092" alt="apekatt" src="https://github.com/user-attachments/assets/0e62d580-028f-4ecc-9fcc-0c3f8b62c1c3" />



*Analysis of the collected emoji sequence using Browser Developer Tools.*

Three primary symbols appeared repeatedly. One acted as a separator, suggesting that the sequence represented Morse code.

| Emoji | Interpretation |
|---|---|
| 🙈 | Dot |
| 🙉 | Dash |
| 🙊 | Letter separator |
| 🙊🙊 | Word separator |
| 🦍 / 🐵 | Message restart markers |

## Solution

Further analysis revealed that the message repeated every 319 ticks.

Some tick values were missing from the collected data. By comparing the positions across repeated sequences, it was possible to reconstruct incomplete parts of the message.

I translated the monkey emojis into Morse code and decoded the resulting sequence.

The decoded message contained a Norwegian sentence followed by the flag.

The recovered flag was successfully submitted to the scoreboard.

## Flag

[FLAG REDACTED]

---

[Back to overview](../../README.md)
