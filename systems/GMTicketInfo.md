# GMTicketInfo (`C_GMTicketInfo`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Events

| Event | Payload | Retail | Forever | Notes |
|---|---|---|---|---|
| `GM_PLAYER_INFO` | name, info | ✅ | ✅ |  |
| `ITEM_RESTORATION_BUTTON_STATUS` |  | ✅ | ✅ |  |
| `PETITION_CLOSED` |  | ✅ | ✅ |  |
| `PETITION_SHOW` |  | ✅ | ✅ |  |
| `PLAYER_REPORT_SUBMITTED` | invitedByGUID | ✅ | ✅ |  |
| `QUICK_TICKET_SYSTEM_STATUS` |  | ✅ | ✅ |  |
| `QUICK_TICKET_THROTTLE_CHANGED` |  | ✅ | ✅ |  |
| `UPDATE_WEB_TICKET` | hasTicket, numTickets, ticketStatus, caseIndex, waitTimeMinutes, waitMessage, caseTitle, caseDescription | ✅ | ✅ |  |

