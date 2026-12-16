# DNS hosting options research

Updated: 2026-12-16

## Key architectural requirement

The Xbox's manual DNS setting points to a **recursive resolver**. A managed authoritative DNS host is not enough: authoritative servers answer for zones they host, while the console needs a resolver that can answer arbitrary lookups and optionally apply controlled overrides.

## Candidate: NextDNS

- Official site: https://nextdns.io/
- Free plan: 300,000 queries/month; pricing page says all features are available on the free tier.
- Feature: Rewrites can override DNS answers for selected domains.
- Plain DNS over IPv4 can be used with configuration-specific resolver addresses and Linked IP setup.
- The free plan continues answering queries after the monthly quota, but custom profile filtering/rewrites may no longer be applied; verify current behavior before relying on it.
- Likely best fit for email-only/no-card constraints, subject to signup flow and account verification checks.
- Caveat: Linked IP ties a profile to the network's public IPv4 address. If the ISP changes that address, the link may need updating. CGNAT can complicate this.
- Sources:
  - https://nextdns.io/pricing
  - https://nextdns.io/
  - https://help.nextdns.io/t/m1hmv0k/which-setup-type-to-use

## Candidate: Public RDNS

- Official site: https://public-rdns.com/
- Free public recursive DNS over plain DNS (UDP/TCP 53), DoH, and DoT; no signup.
- Not suitable for custom per-domain rewrites: it is a public resolver with fixed filtering tiers, not a user-managed profile.
- Useful only as a neutral resolver for ordinary DNS connectivity tests.
- Source: https://public-rdns.com/

## Candidate: Public ADNS

- Official site: https://public-adns.com/
- Free authoritative DNS hosting; zone changes submitted by email; supports UDP/TCP 53.
- Not a recursive resolver for arbitrary Xbox lookups.
- Requires an owned, publicly delegated domain and registrar nameserver/DS changes, so it does not meet the no-domain-purchase constraint by itself.
- Source: https://public-adns.com/

## Candidate: Cloudflare

- Free authoritative DNS and HTTPS Workers are useful for web hosting and automation.
- A normal Worker is not a public UDP/TCP 53 recursive resolver with custom DNS overrides.
- Not a direct fit for the Xbox manual DNS requirement.

## Current recommendation

Test NextDNS as the first candidate. Before changing the Xbox's DNS:
1. Create a free NextDNS account using email only if the signup flow allows it.
2. Create a dedicated profile for 360str2hax.
3. Confirm the dashboard offers custom Rewrites and profile-specific plain-IPv4 DNS addresses.
4. Confirm Linked IP works on the user's internet connection.
5. Test harmless DNS lookups and verify the profile is applied before any console-specific experiment.

No Xbox exploit or DNS-triggered code execution has been demonstrated.
