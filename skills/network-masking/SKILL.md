---
name: network-masking
description: Build network tool requests using privacy-masked values without requesting the original sensitive information.
compatibility: LibreChat MCP agents using the LiteLLM masking gateway.
---

# Working with masked network values

## Recognize usable references

- The gateway deliberately replaces real IP addresses with stable tokens such as `<IP_7f3a9c21d0>`. These are usable references to real values, not missing configuration or example data.
- Continue the investigation with the supplied tokens. Do not ask the operator for an unmasked address merely because it is a token, and do not claim a lookup is impossible for that reason.
- Treat tokens as opaque identifiers. Never guess, decode, shorten, reformat, or invent them. Copy them exactly, including angle brackets and case, in tool arguments and final answers.
- When enabled, the gateway adds the display indicator `▧` locally when restoring exact mapped tokens in replies. Do not generate that indicator yourself or add it to tool arguments; return the tokens unchanged.

## Build and execute requests

1. Keep the requested customer, tenant, VDOM, and datacenter scope. Masking does not authorize broader access or changes.
2. Discover the appropriate available read-only tool and its actual argument schema. Use the same tool and argument fields you would use with the real value.
3. Put the exact supplied token in the string field that expects the address, including inside nested arguments, query strings, filters, URLs, and command strings. The gateway restores recognized IP tokens in returned tool-call arguments before LibreChat executes the request.
4. Preserve surrounding syntax: JSON quoting, field names, CIDR prefix lengths, ports, and query operators. For an address field use `{"ip": "<IP_7f3a9c21d0>"}`; for a subnet filter retain `<IP_7f3a9c21d0>/24`. These illustrate value handling, not tool names or schemas.
5. Execute the available tool rather than merely showing a proposed request. Follow approval requirements. Use the returned facts for the next scoped lookup, and preserve any new tokens exactly.
6. Report only observed results and tool errors. Never describe a proposed or failed lookup as successful.

## Limits and recovery

- Equal stable IP tokens identify the same address. Different tokens do not reveal address ordering, subnet membership, or reachability. Do not perform address arithmetic on tokens; use an available local tool to determine those facts.
- Generic redactions such as `[redacted]`, `<PERSON>`, or masked names, emails, and phone numbers are not guaranteed to be reversible or stable. Do not assume they are executable lookup keys or use their equality to join records.
- If an argument needs a number, an enumerated value, or a derived network value that cannot be determined from the visible data, do not force a token into it. Use a scoped discovery/list operation to obtain a usable object ID or an appropriate local lookup.
- If a tool rejects a token or a generic redaction cannot be used, report that specific limitation and try a scoped lookup using available non-sensitive identifiers. Ask for the missing scope or a usable object ID only if still blocked; never request credentials or require sensitive values to bypass masking.
- Literal setup markers such as `replace-with-...`, `Not documented yet.`, and absent credentials remain genuinely missing information. Do not invent replacements or treat them as mapped tokens.
