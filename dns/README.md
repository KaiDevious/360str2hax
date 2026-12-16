# DNS prototype

The first console-side DNS connectivity milestone has been completed.

## Current resolver test

- Provider: NextDNS
- Configuration: profile-specific IPv4 resolver with Linked IP
- Primary DNS: `45.90.28.156`
- Secondary DNS: `45.90.30.156`
- Linked IP: saved successfully by the user
- Console: Xbox 360 Slim
- Result: the user reports that the Xbox 360 network / Xbox Live connection test succeeds with these DNS settings.

This confirms that the console can use the configured NextDNS resolver for ordinary network connectivity. It does **not** confirm custom DNS rewriting, a console-specific exploit trigger, or code execution.

## NextDNS limitations and next checks

NextDNS is a managed recursive DNS service, not a self-hosted authoritative DNS server with arbitrary control over every DNS response. Treat its profile features (such as rewrites) as a separate capability to test; do not assume they can redirect arbitrary Xbox service traffic or provide an exploit payload.

Next checks:
- Confirm that requests from the Xbox appear in the correct NextDNS profile's query log.
- Test a harmless, user-controlled DNS rewrite only if the profile supports it.
- Verify the rewritten result independently before drawing conclusions.
- Keep ordinary Xbox network functionality intact and document any changes.

## Requirements for a future custom DNS endpoint

- Inbound UDP port 53
- Inbound TCP port 53
- Stable public address or supported hostname
- Ability to configure authoritative records
- Free tier with no trial-only dependency
- Clear limits and acceptable availability

## Hosting caveat

Do not select a host based only on its ability to serve a website or HTTPS worker. Verify inbound DNS transport support first.
