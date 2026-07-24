# Step-by-Step: Connect Claude ↔ GoHighLevel

> **Where to do this:** on your OWN machine or claude.ai — NOT the Claude Code
> cloud session, which is network-blocked from GHL. Your token stays on your machine.

There are two connection methods; for an agency you want **both**:

| | A) GHL official MCP server | B) Claude for Chrome |
|---|---|---|
| Connects | Claude ↔ GHL data/API (~39 tools) | Claude ↔ GHL browser UI |
| Can do | Contacts, pipelines, tags, conversations, custom fields, calendars (read+write, bulk) | Anything clickable: **create sub-accounts**, settings, snapshots |
| Can't do | **Create sub-accounts** (location-scoped) | Bulk/programmatic data ops |
| Best for | Populating & operating each sub-account | Agency-level setup the API can't touch |

---

## METHOD A — MCP server (data / API)

### 1. Create a Private Integration Token (PIT)
1. Log into the new account → switch INTO a sub-account.
2. **Settings → Private Integrations** (a.k.a. API Keys / Private Integrations).
3. **Create New Integration** → name `Claude MCP`.
4. Scopes: View/Edit **Contacts, Conversations, Opportunities, Calendars, Tags, Custom Fields**, View **Locations**.
5. **Create** → copy the token (starts `pit-`). Shown once — save it.

### 2. Get the Location ID
Settings → **Business Profile → Location ID**, or from the sub-account URL:
`.../v2/location/<LOCATION_ID>/...`

### 3. Add the MCP server
- **Server URL:** `https://services.leadconnectorhq.com/mcp/`
- **Headers:** `Authorization: Bearer pit-...`, `locationId: <id>`, `Version: 2021-07-28`

**Claude Code (your laptop):**
```bash
claude mcp add --transport http gohighlevel https://services.leadconnectorhq.com/mcp/ \
  --header "Authorization: Bearer pit-YOUR_TOKEN" \
  --header "locationId: YOUR_LOCATION_ID"
```

**Claude Desktop** — `claude_desktop_config.json` (Settings → Developer → Edit Config):
```json
{
  "mcpServers": {
    "gohighlevel": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://services.leadconnectorhq.com/mcp/",
               "--header", "Authorization: Bearer pit-YOUR_TOKEN",
               "--header", "locationId: YOUR_LOCATION_ID"]
    }
  }
}
```
Quit & reopen Claude Desktop.

### 4. Test
- "Using the gohighlevel tools, list 5 contacts in my location."
- "Create a contact named Test Lead with tag demo-data."

> One PIT = one sub-account. For all five, create a PIT per sub-account and add a
> second entry (e.g. `gohighlevel-salon`), or connect one at a time.

### What the ~39 MCP tools cover
Contacts, opportunities/pipelines, tags, conversations/messages, calendars,
custom fields, tasks, notes. **Not** sub-account creation (agency-level).

---

## METHOD B — Claude for Chrome (browser UI, for sub-account creation)
1. Install **Claude for Chrome** (Chrome Web Store; needs a paid Claude plan), sign in.
2. Pin it; open the side panel next to your GHL tab.
3. Keep **"ask before acting"** mode ON (it proposes each step, waits for approval).
4. Open agency → Sub-Accounts, then: "Create a blank sub-account named
   Demo – Hair Salon, Central time, Dallas TX." Approve each action.

---

## Recommended combo for your agency goal
1. **Chrome extension** → create the 5 sub-accounts (agency UI).
2. **MCP server** (one PIT per sub-account) → let Claude push the 300 demo leads,
   build pipelines, add tags — programmatically, no drag-drop.
3. Run the interactive demo in sales meetings.

## Security
- Token lives only on your machine's config. Never paste it into a shared chat/repo.
- Revoke/rotate anytime in GHL → Private Integrations; data stays intact.
