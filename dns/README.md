# DNS prototype

The first DNS milestone is a harmless resolver/authoritative-response test, independent of the Xbox.

## Requirements for a future public endpoint

- Inbound UDP port 53
- Inbound TCP port 53
- Stable public address or supported hostname
- Ability to configure authoritative records
- Free tier with no trial-only dependency
- Clear limits and acceptable availability

## Initial test cases

- Query an ordinary A record and verify the returned address.
- Query an AAAA record and verify the configured response.
- Repeat over UDP and TCP.
- Verify that unrelated names receive safe, predictable answers.
- Confirm that no traffic is redirected until a deliberate test record is configured.

## Hosting caveat

Do not select a host based only on its ability to serve a website or HTTPS worker. Verify inbound DNS transport support first.
