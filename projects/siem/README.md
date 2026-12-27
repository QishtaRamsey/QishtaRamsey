# Investigating a five-second heartbeat

In a team investigation of a 9,148-packet capture, I used Zeek to measure connection timing and checked the activity in my Graylog dashboard. My teammates independently examined event timing, transfer sizes, TLS fingerprints and intrusion detection results.

## From packets to intervals

I built my monitoring lab on Kali Linux with Docker, Graylog, MongoDB and OpenSearch. Filebeat forwarded logs to Graylog. For this investigation I isolated one client and one destination on TCP port 443, ordered Zeek connection starts by time and compared consecutive starts. Counting packets instead would mix handshakes and retransmissions into the timing signal.

| Gap between starts | Count |
|---|---:|
| Under 5 seconds | 8 |
| 5 through 6 seconds | 615 |
| Over 6 seconds | 36 |

The 660 sessions produced 659 gaps. The mean was 5.460 seconds and the median was 5.361 seconds. About 93.3% fell within the same one-second band. The regularity warranted investigation, but a scheduled updater could produce similar timing. I separated the evidence for automation from the team's subsequent malware attribution.

## Try the calculation

Run `python3 intervals.py` for a synthetic example. To analyze a single filtered connection group, pass a text file of numeric start times in seconds with one timestamp per line. The script sorts the input and retains simultaneous starts. The original capture and logs are excluded.
