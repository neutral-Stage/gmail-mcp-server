# Gmail MCP Server — Complete 22-Tool Reference & Query Cheatsheet

This skill pack is purpose-built for the open-source **`gmail-mcp-server`** (`npx @sar333/gmail-mcp-server`) and works cleanly with any MCP-compatible Gmail connector exposing equivalent tools.

## Tool Catalog (22 Tools)

### Search & Read
- `search_emails({ query, maxResults=20, pageToken })` — Search Gmail with full Gmail query syntax. Returns lightweight metadata (`id`, `threadId`, `snippet`, `labelIds`, `from`, `to`, `subject`, `date`) and `nextPageToken`. **Always start here for metadata-first screening.**
- `get_email({ id, preferHtml=false })` — Retrieve full message headers, decoded body (plain text by default), and attachment metadata (`filename`, `mimeType`, `attachmentId`, `size`).
- `get_thread({ threadId, preferHtml=false })` — Fetch every message in a conversation thread in chronological order. Use before drafting any reply.
- `get_attachment({ messageId, attachmentId })` — Download base64-encoded attachment payload (call `get_email` first to inspect filename/size/attachmentId).

### Compose & Drafts
- `create_draft({ to, subject, body, cc, bcc, isHtml=false, threadId })` — **Default safe compose action.** Saves a draft in Gmail without sending; pass `threadId` to attach a reply draft directly inside an existing thread.
- `send_email({ to, subject, body, cc, bcc, isHtml=false })` — Send a new email. Requires explicit user confirmation.
- `reply_email({ id, body, replyAll=false, isHtml=false, cc })` — Reply in-thread with automatic `In-Reply-To`, `References`, and `Re:` subject headers. Requires explicit user confirmation.
- `forward_email({ id, to, note="", cc, isHtml=false })` — Forward an email with an optional note prepended. Requires explicit user confirmation.

### Organize & Bulk Automation
- `modify_email({ id, addLabelIds=[], removeLabelIds=[] })` — Add or remove system/custom label IDs on a single message (e.g., remove `UNREAD` or `INBOX`, add `STARRED` or custom `Label_123`).
- `batch_modify_emails({ ids, addLabelIds=[], removeLabelIds=[] })` — Modify up to 1,000 message IDs in a single API call.
- `advanced_filter({ query, maxResults=100, action="none", labelId, dryRun=true })` — Search + bulk action (`none`, `markRead`, `markUnread`, `archive`, `trash`, `star`, `unstar`, `applyLabel`, `removeLabel`). **Always run with `dryRun: true` first.**
- `trash_email({ id })` — Move one email to Trash (30-day recoverable).
- `untrash_email({ id })` — Restore one email from Trash.
- `batch_trash_emails({ ids })` — Move up to 1,000 emails to Trash.
- `mark_spam({ ids })` — Move one or more emails to Spam.

### Labels
- `list_labels()` — Return all system and user labels with their exact `id`, `name`, `messagesTotal`, and `messagesUnread`. **Always call before `modify_email` or `create_label` to avoid duplicate labels or invalid IDs.**
- `create_label({ name, messageListVisibility="show", labelListVisibility="labelShow" })` — Create a label; use `/` for nested folders (e.g., `Triage/Urgent`, `CRM/Warm-Leads`).
- `delete_label({ labelId })` — Delete a user-created label (system labels cannot be deleted).

### Contact Extraction & Formatting
- `extract_addresses({ query, maxMessages=100, fields=["from","to"] })` — Extract deduplicated `{ name, email, count }` records from matching messages. Ideal input for `scripts/crm_scorer.py`.
- `format_emails({ emails, fields, filterBy, sortBy, outputFormat="json" })` — Filter, sort, and format fetched email objects into `json`, `table`, or `summary`.

### Profile & Relationship History
- `get_profile()` — Get authenticated user's `emailAddress`, `messagesTotal`, `threadsTotal`, and `historyId`.
- `get_frequent_contacts({ maxSent=100 })` — Scan recent `in:sent` messages to rank top 50 most-contacted addresses without requiring Google Contacts scope.

## High-Signal Gmail Query Cheatsheet

| Goal | Gmail Search Query |
|---|---|
| Unread inbox from last 7 days | `in:inbox is:unread newer_than:7d` |
| Unread newsletters & promos | `in:inbox is:unread (category:promotions OR unsubscribe OR list:)` |
| Sent messages awaiting reply (3–21d) | `in:sent newer_than:21d older_than:3d -in:chats` |
| Invoices & receipts this quarter | `(invoice OR receipt OR statement) has:attachment newer_than:90d` |
| External business senders only | `in:inbox newer_than:30d -from:noreply -from:no-reply -from:notifications -category:promotions` |
| Specific company domain history | `(from:@acme.com OR to:@acme.com)` |
| Large storage-hog emails | `has:attachment larger:10M older_than:180d` |

## Important API & Security Notes

- OAuth scope is intentionally limited to `https://www.googleapis.com/auth/gmail.modify` — the server **cannot permanently delete** emails (Trash is always 30-day recoverable) and has no admin privileges.
- Always pass custom label **IDs** (like `Label_42` from `list_labels`), never display names, to `addLabelIds` / `removeLabelIds` / `labelId`.
- System label IDs are uppercase strings: `INBOX`, `UNREAD`, `STARRED`, `IMPORTANT`, `SENT`, `DRAFT`, `TRASH`, `SPAM`.
