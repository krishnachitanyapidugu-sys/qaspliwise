<!-- adis-uuid: bdbfe09b-ac4a-430f-b92b-6f6814a8fc74 -->
# Plan for script batch #38

Made by the QA agent before any script was written (2026-12-22 10:57 UTC). Every script in the batch was written from it.

No shared DB setups are grounded in this repository. The app only exposes Splitwise routes and tables, so the 44 campaign, OTP, wallet, and PWA cases cannot be seeded or scripted against this codebase as written.

## Shared setups (0)

None: every case starts from the seeded baseline.

## Cases (44)

| Case | Runs after | Approach |
|---|---|---|
| TC-2438 Verify if CardNumber related validations are ignored while uploading campaign data | — | Out of scope for this repository. The code only supports Splitwise flows such as sign-in, groups, expenses, balances, settle-up, activity, API balances, and the dev mailbox; there is no campaign upload route or CardNumber validation path to exercise. |
| TC-2439 Verify that for singapore market if validation is shown by entering wrong OTP | — | Out of scope for this repository. There is no OTP screen, market-specific validation, or redirect logic in the app code to plan against. |
| TC-2454 Verify that OTP text changes should be changes based on the apha numeric ddmmyy format replace with 0 with o, 1 with i and 5 with s | — | Out of scope for this repository. The repository has no invitation-link or OTP text rendering paths, so the alpha-numeric OTP label change cannot be grounded here. |
| TC-2458 Verify , that user will be again with the OTP flow | — | Out of scope for this repository. There is no install-app, add-card, cache-clearing, or OTP-flow persistence logic in the Splitwise app. |
| TC-2459 Verify , User will be able to enter the OTP | — | Out of scope for this repository. The app does not implement invitation links, OTP entry, or a landing-home redirect flow. |
| TC-2460 Ensure that new implementation link should work all the mobile web browser for android . | — | Out of scope for this repository. The codebase is a server-rendered Splitwise app and does not contain the mobile-web browser implementation referenced by the case. |
| TC-2461 Ensure that new implementation link should work all the web browser ;like chrome | — | Out of scope for this repository. There is no cross-browser relogin page in the app routes or UI templates. |
| TC-2462 Ensure After clearing the cache, the user should not need to reinstall the card. The blank PWA issue should resolve automatically, and the card should refresh on its own. | — | Out of scope for this repository. The app has no PWA shell, cache-refresh behavior, or card reinstall flow. |
| TC-2463 Ensure that PWA should be load with all the data | — | Out of scope for this repository. The Splitwise app does not have a PWA card/app screen or the all-data load path described in the case. |
| TC-2464 Verify the UI of Relogin page | — | Out of scope for this repository. There is no relogin page UI in the app, so browser/device-specific UI checks cannot be grounded here. |
| TC-2465 Verify , below features should be redirect to the respective URL link . 1.memberlogin 2.benefits 3.offers 4.membership T&C. | — | Out of scope for this repository. The codebase has no wallet integration, gpay button, or URL routing for memberlogin, benefits, offers, or membership T&C. |
| TC-2467 Verify , after adding the card to the wallet ensure that slogan which is requested by client should be get display "El programa de lealtad para tu hogar" | — | Out of scope for this repository. The app does not render a slogan below an add-to-wallet action, so the requested text cannot be planned from this code. |
| TC-2468 Verify , in the PWA application slogan change need to be update below the "add to wallet" Acumula puntos, obtén ahorros especiales, asiste a talleres, eventos y mucho más para ti. Empieza hoy a disfrutar de estos grandes beneficios exclusivos para miembro | — | Out of scope for this repository. There is no PWA landing page or wallet-adjacent slogan block in the Splitwise app. |
| TC-2472 Ensure that Ecard name should be changed to 'El Programma de lealtad que te recompensa todo el alno | — | Out of scope for this repository. The repository has no Google Wallet card-name rendering or wallet launch flow. |
| TC-2473 Verify , slogan changes should get reflected in 'Google wallet ' as per the client request | — | Out of scope for this repository. The code does not include Google Wallet integration or slogan propagation into a wallet app. |
| TC-2474 Verify the label change on UI should "Google Pay" should now be displayed as "Google Wallet". | — | Out of scope for this repository. There is no Ecard landing screen or Google Pay to Google Wallet label swap in the app. |
| TC-2475 Verify, In the PWA application Google pay should replace with Google wallet | — | Out of scope for this repository. The Splitwise app does not have a PWA home screen or an add-to-home-screen wallet label to verify. |
| TC-2476 Verify, In the Ecard landing screen Google pay should replace with Google wallet when the user switch the langauge english to mexico | — | Out of scope for this repository. The code has no language toggle on an Ecard landing screen and no wallet label rendering to verify. |
| TC-2495 Check for offer Message displayed | — | Out of scope for this repository. The app has no campaign upload flow or offer-message rendering, so there is no seeded state to define. |
| TC-2496 Check for Message label is in Bold font | — | Out of scope for this repository. There is no offer message UI or typography path in the app to test font weight against. |
| TC-2497 Check for user can change offer message language depend on market | — | Out of scope for this repository. The repository does not implement offer-message language switching by market. |
| TC-2499 Check for offer message can be send for androi/apple/gpay or all | — | Out of scope for this repository. There is no provider-ID-driven campaign delivery logic in the Splitwise codebase. |
| TC-2500 Check for Campaign managment screen is displayed | — | Out of scope for this repository. The app does not have a Campaign Management screen or a CMT entrypoint route. |
| TC-2501 Check for Market name and Code displayed in Campaign Management screen | — | Out of scope for this repository. There is no campaign-management table with market name and code in the app schema or routes. |
| TC-2502 Check for 'Click here to Login' button is present in Camapaign Management screen | — | Out of scope for this repository. The code has no Campaign Management screen, so there is no 'Click here to Login' button to verify. |
| TC-2503 Check for Camapaign management Home screen is displayed | — | Out of scope for this repository. The app does not sign in with a Microsoft account or render a campaign-management home screen. |
| TC-2504 Check for the Ui of Home screen | — | Out of scope for this repository. The Splitwise dashboard and group pages do not contain the requested campaign-management header, logout icon, or campaigns table. |
| TC-2505 Check for the Campaign table | — | Out of scope for this repository. The app has no campaigns table and no columns named Campaign Name, Start Date, End Date, Active, Market, or Type. |
| TC-2506 Check for columns of campaign are sortable | — | Out of scope for this repository. There is no campaign table in the codebase, so sortable campaign columns cannot be grounded here. |
| TC-2507 Notifcation should be on when the user installed the app , and open it | — | Out of scope for this repository. The app has no notification toggle, mobile install state, or push-notification persistence behavior. |
| TC-2508 Check for Upload Campaign screen is displayed | — | Out of scope for this repository. There is no Upload Campaign menu in the Splitwise routes or templates. |
| TC-2509 Check for user can Upload campaign | — | Out of scope for this repository. The repository has no CSV campaign-upload form or submit handler to seed against. |
| TC-2510 Check for duplicate campaign name csv file will not upload | — | Out of scope for this repository. Duplicate campaign-name validation is not implemented anywhere in the Splitwise app. |
| TC-2511 Check for uploaded campaign data will display in campaign table | — | Out of scope for this repository. The code has no campaign table to update after upload. |
| TC-2512 Check for user can stop campaigns | — | Out of scope for this repository. There is no stop-campaign action, confirmation modal, or stopped-status column in the app. |
| TC-2515 Check for user can't add duplicate card of same membership | — | Out of scope for this repository. The app does not manage wallet cards or duplicate-card prevention. |
| TC-2516 Check the Ikea family card should be in blue colour | — | Out of scope for this repository. There is no Apple Wallet flow or card-color rendering in the Splitwise codebase. |
| TC-2522 Verify ,Ui of the wallet screen when the user added the card Ikea logo should be present Ikea family and loyality program content should be present | — | Out of scope for this repository. The code has no wallet screen, Ikea card content, or wallet-open flow to plan against. |
| TC-2524 Verify , Card should be readable | — | Out of scope for this repository. Card readability in a wallet app is not represented in the Splitwise routes or schema. |
| TC-2531 Verify , once the user click on 'Add to google wallet' , user should redirect to 'Google wallet' screen where he can able to add the cart or open the cart | — | Out of scope for this repository. There is no 'Add to google wallet' button or redirect to a wallet screen in the app. |
| TC-2536 Check for login of the user | — | Out of scope for this repository. The app does not expose an invite-link route or an IKEA OTP screen. |
| TC-2539 Check for language change on OTP screen | — | Out of scope for this repository. There is no OTP screen or language dropdown in the Splitwise app. |
| TC-2541 Ensure that the membership card number is masked correctly (e.g., showing only the last 4 digits, like **** **** **** 1234). | — | Out of scope for this repository. The repository has no installed-wallet card details page or masked-membership-number logic. |
| TC-2543 Active member can open Membership Card from home screen and see masked number plus QR code | — | Out of scope for this repository. The Splitwise app does not have a membership-card home entry, masked-number display, or QR code view. |

## Risks

- The repository is a Splitwise app with routes like /login, /groups, /activity, /api/groups/:id/balances, and /dev/mailbox, while every selected case describes campaign-management, OTP, PWA, or wallet behavior that does not exist here.
- Because no matching UI, routes, or tables exist, any attempt to create DB seeds for these cases would be invented and ungrounded in the codebase.
- If these cases belong to a different repository, they need to be re-targeted before QA scripting can proceed.

## The plan as the agent wrote it

```json
{
  "cases": [
    {
      "approach": "Out of scope for this repository. The code only supports Splitwise flows such as sign-in, groups, expenses, balances, settle-up, activity, API balances, and the dev mailbox; there is no campaign upload route or CardNumber validation path to exercise.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2438
    },
    {
      "approach": "Out of scope for this repository. There is no OTP screen, market-specific validation, or redirect logic in the app code to plan against.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2439
    },
    {
      "approach": "Out of scope for this repository. The repository has no invitation-link or OTP text rendering paths, so the alpha-numeric OTP label change cannot be grounded here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2454
    },
    {
      "approach": "Out of scope for this repository. There is no install-app, add-card, cache-clearing, or OTP-flow persistence logic in the Splitwise app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2458
    },
    {
      "approach": "Out of scope for this repository. The app does not implement invitation links, OTP entry, or a landing-home redirect flow.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2459
    },
    {
      "approach": "Out of scope for this repository. The codebase is a server-rendered Splitwise app and does not contain the mobile-web browser implementation referenced by the case.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2460
    },
    {
      "approach": "Out of scope for this repository. There is no cross-browser relogin page in the app routes or UI templates.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2461
    },
    {
      "approach": "Out of scope for this repository. The app has no PWA shell, cache-refresh behavior, or card reinstall flow.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2462
    },
    {
      "approach": "Out of scope for this repository. The Splitwise app does not have a PWA card/app screen or the all-data load path described in the case.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2463
    },
    {
      "approach": "Out of scope for this repository. There is no relogin page UI in the app, so browser/device-specific UI checks cannot be grounded here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2464
    },
    {
      "approach": "Out of scope for this repository. The codebase has no wallet integration, gpay button, or URL routing for memberlogin, benefits, offers, or membership T&C.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2465
    },
    {
      "approach": "Out of scope for this repository. The app does not render a slogan below an add-to-wallet action, so the requested text cannot be planned from this code.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2467
    },
    {
      "approach": "Out of scope for this repository. There is no PWA landing page or wallet-adjacent slogan block in the Splitwise app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2468
    },
    {
      "approach": "Out of scope for this repository. The repository has no Google Wallet card-name rendering or wallet launch flow.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2472
    },
    {
      "approach": "Out of scope for this repository. The code does not include Google Wallet integration or slogan propagation into a wallet app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2473
    },
    {
      "approach": "Out of scope for this repository. There is no Ecard landing screen or Google Pay to Google Wallet label swap in the app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2474
    },
    {
      "approach": "Out of scope for this repository. The Splitwise app does not have a PWA home screen or an add-to-home-screen wallet label to verify.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2475
    },
    {
      "approach": "Out of scope for this repository. The code has no language toggle on an Ecard landing screen and no wallet label rendering to verify.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2476
    },
    {
      "approach": "Out of scope for this repository. The app has no campaign upload flow or offer-message rendering, so there is no seeded state to define.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2495
    },
    {
      "approach": "Out of scope for this repository. There is no offer message UI or typography path in the app to test font weight against.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2496
    },
    {
      "approach": "Out of scope for this repository. The repository does not implement offer-message language switching by market.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2497
    },
    {
      "approach": "Out of scope for this repository. There is no provider-ID-driven campaign delivery logic in the Splitwise codebase.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2499
    },
    {
      "approach": "Out of scope for this repository. The app does not have a Campaign Management screen or a CMT entrypoint route.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2500
    },
    {
      "approach": "Out of scope for this repository. There is no campaign-management table with market name and code in the app schema or routes.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2501
    },
    {
      "approach": "Out of scope for this repository. The code has no Campaign Management screen, so there is no 'Click here to Login' button to verify.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2502
    },
    {
      "approach": "Out of scope for this repository. The app does not sign in with a Microsoft account or render a campaign-management home screen.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2503
    },
    {
      "approach": "Out of scope for this repository. The Splitwise dashboard and group pages do not contain the requested campaign-management header, logout icon, or campaigns table.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2504
    },
    {
      "approach": "Out of scope for this repository. The app has no campaigns table and no columns named Campaign Name, Start Date, End Date, Active, Market, or Type.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2505
    },
    {
      "approach": "Out of scope for this repository. There is no campaign table in the codebase, so sortable campaign columns cannot be grounded here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2506
    },
    {
      "approach": "Out of scope for this repository. The app has no notification toggle, mobile install state, or push-notification persistence behavior.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2507
    },
    {
      "approach": "Out of scope for this repository. There is no Upload Campaign menu in the Splitwise routes or templates.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2508
    },
    {
      "approach": "Out of scope for this repository. The repository has no CSV campaign-upload form or submit handler to seed against.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2509
    },
    {
      "approach": "Out of scope for this repository. Duplicate campaign-name validation is not implemented anywhere in the Splitwise app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2510
    },
    {
      "approach": "Out of scope for this repository. The code has no campaign table to update after upload.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2511
    },
    {
      "approach": "Out of scope for this repository. There is no stop-campaign action, confirmation modal, or stopped-status column in the app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2512
    },
    {
      "approach": "Out of scope for this repository. The app does not manage wallet cards or duplicate-card prevention.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2515
    },
    {
      "approach": "Out of scope for this repository. There is no Apple Wallet flow or card-color rendering in the Splitwise codebase.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2516
    },
    {
      "approach": "Out of scope for this repository. The code has no wallet screen, Ikea card content, or wallet-open flow to plan against.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2522
    },
    {
      "approach": "Out of scope for this repository. Card readability in a wallet app is not represented in the Splitwise routes or schema.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2524
    },
    {
      "approach": "Out of scope for this repository. There is no 'Add to google wallet' button or redirect to a wallet screen in the app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2531
    },
    {
      "approach": "Out of scope for this repository. The app does not expose an invite-link route or an IKEA OTP screen.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2536
    },
    {
      "approach": "Out of scope for this repository. There is no OTP screen or language dropdown in the Splitwise app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2539
    },
    {
      "approach": "Out of scope for this repository. The repository has no installed-wallet card details page or masked-membership-number logic.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2541
    },
    {
      "approach": "Out of scope for this repository. The Splitwise app does not have a membership-card home entry, masked-number display, or QR code view.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2543
    }
  ],
  "risks": [
    "The repository is a Splitwise app with routes like /login, /groups, /activity, /api/groups/:id/balances, and /dev/mailbox, while every selected case describes campaign-management, OTP, PWA, or wallet behavior that does not exist here.",
    "Because no matching UI, routes, or tables exist, any attempt to create DB seeds for these cases would be invented and ungrounded in the codebase.",
    "If these cases belong to a different repository, they need to be re-targeted before QA scripting can proceed."
  ],
  "setups": [],
  "summary": "No shared DB setups are grounded in this repository. The app only exposes Splitwise routes and tables, so the 44 campaign, OTP, wallet, and PWA cases cannot be seeded or scripted against this codebase as written."
}
```
