# Test record for the OpenAI research interface

15 December 2026, Windows host and PCP-OS Enterprise research guest. Tests used a local credential reference. Credentials, local paths, live transcripts and account identifiers are excluded from this distribution.

| Check | Observed result |
| --- | --- |
| Authenticated catalog | All four supported aliases listed |
| Windows parent, GPT-6.2 Sol | Completed. 75 input and 197 output tokens |
| PCP-OS, GPT-6.3 Astra | Completed. 162 input and 461 output tokens |
| Live guest readback | All 1,663 bytes matched. 273 frames reclaimed, free count restored |
| Standard-rate estimate for the two generations | USD 0.021856 before adjustments |
| Offline guest at both byte limits | 16,384 bytes sent, 32,768 returned. 81 frames each way after boot filtering. 276 memory frames reclaimed |
| Hidden-window checks | Both routes returned the expected Unicode echo and disabled competing controls during the operation |
| Local checks, optimization enabled | 110 passed, including the error paths for altered inputs, incomplete returns, missing receipts, credentials and duplicate dispatch |

The authenticated calls used unclassified mathematical questions. Sol evaluated three power traces at a prescribed parameter, obtaining 12, −26 and 84. Astra checked an interpolation argument and identified poor conditioning when the chosen arguments cluster. These observations establish operation of the two paths. Mathematical conclusions require independent arguments.

The guest boot used the kernel measurement `8337c67cc9b1b9b1177cca6b2b808a3850bd9b45b4c7490f08a904d60d693d8e` and a fresh session value for each client. The recorded boot check covers startup, measured application, approved bytes, response validation and normal exit. It supplies no independent attestation of the host. The maximum-size test substituted a local answer. The models can return different words or incur different charges in later runs.
