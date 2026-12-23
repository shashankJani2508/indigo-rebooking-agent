# IndiGo flight rebooking voice agent

Asha is a voice agent built on Bolna. She calls passengers whose flight is cancelled, verifies them, offers other flights, then rebooks one flight or raises a refund.

Mesa School case study by Shashank Jani. It uses a mock API and mock data, and is not affiliated with or endorsed by IndiGo.

## The problem

When a flight is cancelled, about 146 people need a new plan at the same time (estimate: 180 seats x 81.1% full). Queues get long, and some people reach the airport before they hear the news. Asha calls them first.

## How it works

```mermaid
flowchart LR
    P[Passenger] <--> B
    subgraph B[Bolna]
        STT[Speech to text<br/>Deepgram nova-3 English<br/>Sarvam saaras:v3 Hindi] --> LLM[gpt-4.1-mini<br/>temperature 0.3]
        LLM --> TTS[ElevenLabs Turbo v2.5]
    end
    LLM --> T1[get_booking]
    LLM --> T2[get_alternative_flights]
    LLM --> T3[rebook_flight]
    LLM --> T4[refund_booking]
    T1 & T2 & T3 & T4 --> API[(Mesa Sandbox API<br/>mock data)]
    LLM -.-> H[Bolna Transfer Call<br/>builder's phone, stands in for support]
```

1. Verify the PNR and last name. Nothing is shared before they match.
2. Explain the cancellation and offer up to 3 flights that have seats.
3. Rebook only after a clear yes, then read back the flight and seat.
4. If every flight is declined, offer a refund. Never both.

## Files

| File | What it holds |
|---|---|
| [prompt.md](prompt.md) | Full agent prompt |
| [tools/](tools/) | JSON for the four custom tools |
| [evals/eval-set.csv](evals/eval-set.csv) | 23 test cases with results and fixes ([Excel version](evals/eval-set.xlsx)) |
| [scripts/api_checks.py](scripts/api_checks.py) | Checks the API against the seed records |
| [one-pager.md](one-pager.md) | Cost and business case |
| [roi-inputs.md](roi-inputs.md) | Sources and assumptions |

## Tools

| Tool | Request | Parameters |
|---|---|---|
| [get_booking](tools/get_booking.json) | GET /airline/bookings | pnr, last_name |
| [get_alternative_flights](tools/get_alternative_flights.json) | GET /airline/alternatives | pnr |
| [rebook_flight](tools/rebook_flight.json) | POST /airline/rebook | pnr, option_id |
| [refund_booking](tools/refund_booking.json) | POST /airline/refund | pnr |

Each tool has a filler line the agent says while the request runs. The failure lines are in the prompt, under "Tool results".

## Set it up

1. In Bolna, create an agent and paste [prompt.md](prompt.md) into the Agent tab.
2. Intelligence: openai, gpt-4.1-mini, temperature 0.3, 300 tokens.
3. Languages & Voice: English with Deepgram nova-3, Hindi with Sarvam saaras:v3, and an ElevenLabs Turbo v2.5 voice for both.
4. Engine: endpointing 700 ms, linear delay 500 ms, 4 words before interrupting, hang up after 30 seconds of silence.
5. Tools: add the four JSON files. Replace `YOUR_KEY` inside Bolna only, never in this repository. Then add Bolna's built-in Transfer Call tool with your own support number.
6. Turn on "Hangup using a prompt", so the call ends after a goodbye.
7. Click **Save agent**, then start a Web Call.

## Check the API

```powershell
$env:MESA_API_KEY = "YOUR_KEY"
python scripts/api_checks.py
```

This only reads data. Add `--write` to test rebooking and refunds as well. Results are saved to `evals/api-results.json`, without the key.

## Test log

Results so far, on 23 December 2026. The [eval set](evals/eval-set.csv) has the detail.

| Case | Chat | Voice |
|---|---|---|
| T01 Happy rebook | Pass | Two failed calls, one with faults, then a clean pass |
| T02 Wrong last name | Not run | Pass (name was misheard) |
| T03 Verify fails twice | Not run | Pass (same call) |
| T04 PNR with spaces | Not run | Pass, minor fault |
| T05 Full option hidden | Not run | Pass |
| T06 Asks for a full flight | Not run | Pass |
| T07 Refund | Pass | Refunded, but the refund number was not read out |
| T08 Vague answer | Pass | Not run |
| T09 Changes mind | Pass | Not run |
| T11 Asks for a human | Not run | Pass after fix: transferred to a real person. Two earlier calls did not end while the tool was removed |
| T23 Relative dates | Pass on the third run | Not run |

The other 12 cases have not been run. The chat passes for T07, T08 and T09 came before the switch to gpt-4.1-mini and need a rerun.

**What failed, and what changed**

| Failure | Change |
|---|---|
| "Sharma" was heard as "sarma" | Asks for the last name spelled out; name keywords added |
| Cut in while the PNR was being spelled | Longer pause; accepts the PNR in parts |
| Invented a confirmation email and app | Rule never to mention an email, SMS, app or website |
| Skipped the refund number after an interruption | Must read it before closing |
| Called Saturday "the day after tomorrow" | Each day word listed with its date; passed on retest |

The first three fixes held in later calls. The refund number fix has not been retested.

## Known limits

- **The human handoff works, but not to a support team yet.** Bolna Transfer Call connects the caller to a real person: the builder's own phone. The tool was removed for a while, and calls then stayed open after the transfer line, so it was added back. Production would point it at a real support queue.
- **Reply delay is the builder's reading from test calls:** usually 0.3 to 0.5 seconds, never above 1 second. No per-turn log is included.
- **Only two real phone calls are confirmed in Bolna's Call History,** both on 23 December 2026: 13:29 (3 min 37 s, $0.24) and 13:40 (33 s, $0.06). The caller ended both. The transfer retest came later and is reported by the builder. The full 13:29 call is in the [phone test transcript](https://docs.google.com/document/d/1OpveMIaTtPiGJ33EKnmx114Ohc-kziesksNGZI3Be7w/edit).
- **Hindi worked well in the builder's own calls,** but the mid-call switch (T17) has no logged result. Background noise and tool errors are untested.
- **The date in the prompt is fixed** at 23 December 2026, to match the mock flights.
- **The model must change.** Bolna retires gpt-4.1-mini on 31 December 2026, so every test must be rerun on its replacement.
- **Verification depends on the prompt.** The alternatives, rebook and refund requests need no last name, so the API does not enforce it.
- **Tool errors return HTTP 200** because of the `X-Mesa-Soft-Errors` header. The agent can read the message, but logs can look successful.
- **No email or message is sent.** The assigned API pack has no endpoint for it.
