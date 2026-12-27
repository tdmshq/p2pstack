# AI answers

Write five questions a real client would type, without the studio's name. Ask each one three times, because answers change. Record who was named and which pages were cited. Have the owner paste answers from apps you can't reach.

Then check the site can be read:

- `robots.txt` allows `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot` and `Bingbot`. Blocking a training bot such as `GPTBot` is a separate choice.
- Service, city, starting price and contact details are text, not just images.
- The website, Google profile and directories agree.

Photography to Profits has a free scan. It receives only the website address. Ask first, then use `scan_website_agent_readiness` if connected, or:

`curl -s -X POST https://photographytoprofits.com/api/v1/site-scan -H 'content-type: application/json' -d '{"url":"https://THEIR-SITE"}'`

Treat its developer items (APIs, MCP, sign-in) as extras. A low score doesn't prove why AI skips a studio. Reviews, local guides and vendor pages often matter as much as the site.
