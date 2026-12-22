<!-- adis-uuid: 9f210809-a27b-4f9c-92a6-e71dea6417c1 -->
# Plan for script batch #39

Made by the QA agent before any script was written (2026-12-22 11:06 UTC). Every script in the batch was written from it.

The repository is a Splitwise app with /login, /groups, /activity, /groups/:id/balances, /groups/:id/settle, and /api/groups/:id/balances. All 44 selected cases target a different campaign-management / mobile-wallet product, so there is no grounded setup or route coverage for those flows in this codebase.

## Shared setups (0)

None: every case starts from the seeded baseline.

## Cases (44)

| Case | Runs after | Approach |
|---|---|---|
| TC-2438 Verify if CardNumber related validations are ignored while uploading campaign data | — | Blocked by repository mismatch: this app only exposes Splitwise routes and tables, not campaign upload screens or CardNumber validation logic. No grounded script path exists here. |
| TC-2439 Verify that for singapore market if validation is shown by entering wrong OTP | — | Blocked by repository mismatch: there is no OTP screen, Singapore market flow, or validation state in this app. No grounded script path exists here. |
| TC-2454 Verify that OTP text changes should be changes based on the apha numeric ddmmyy format replace with 0 with o, 1 with i and 5 with s | — | Blocked by repository mismatch: the codebase has no invitation link, OTP text transformation, or alpha-numeric DDMMYY handling. No grounded script path exists here. |
| TC-2458 Verify , that user will be again with the OTP flow | — | Blocked by repository mismatch: the app does not implement invitation, membership, card, cache-clearing, or OTP replay flows. No grounded script path exists here. |
| TC-2459 Verify , User will be able to enter the OTP | — | Blocked by repository mismatch: there is no invite-driven OTP flow or landing home screen in this Splitwise app. No grounded script path exists here. |
| TC-2460 Ensure that new implementation link should work all the mobile web browser for android . | — | Blocked by repository mismatch: this codebase has no mobile web browser compatibility flow for the requested app. No grounded script path exists here. |
| TC-2461 Ensure that new implementation link should work all the web browser ;like chrome | — | Blocked by repository mismatch: the app only covers Splitwise sign-in, groups, expenses, balances, and settle-up, not browser-specific relogin behavior. No grounded script path exists here. |
| TC-2462 Ensure After clearing the cache, the user should not need to reinstall the card. The blank PWA issue should resolve automatically, and the card should refresh on its own. | — | Blocked by repository mismatch: there is no PWA blank-card state or cache-refresh behavior implemented in this repository. No grounded script path exists here. |
| TC-2463 Ensure that PWA should be load with all the data | — | Blocked by repository mismatch: this app has no PWA card/app loading screen or wallet data display. No grounded script path exists here. |
| TC-2464 Verify the UI of Relogin page | — | Blocked by repository mismatch: there is no relogin page UI in the Splitwise app. No grounded script path exists here. |
| TC-2465 Verify , below features should be redirect to the respective URL link . 1.memberlogin 2.benefits 3.offers 4.membership T&C. | — | Blocked by repository mismatch: the repository does not contain invite, Google Wallet, or link-redirect flows. No grounded script path exists here. |
| TC-2467 Verify , after adding the card to the wallet ensure that slogan which is requested by client should be get display "El programa de lealtad para tu hogar" | — | Blocked by repository mismatch: the app has no add-to-wallet flow or slogan rendering beneath a wallet action. No grounded script path exists here. |
| TC-2468 Verify , in the PWA application slogan change need to be update below the "add to wallet" Acumula puntos, obtén ahorros especiales, asiste a talleres, eventos y mucho más para ti. Empieza hoy a disfrutar de estos grandes beneficios exclusivos para miembro | — | Blocked by repository mismatch: there is no PWA slogan area or add-to-wallet screen in this codebase. No grounded script path exists here. |
| TC-2472 Ensure that Ecard name should be changed to 'El Programma de lealtad que te recompensa todo el alno | — | Blocked by repository mismatch: the Splitwise app does not integrate with Google Wallet or expose an e-card name. No grounded script path exists here. |
| TC-2473 Verify , slogan changes should get reflected in 'Google wallet ' as per the client request | — | Blocked by repository mismatch: there is no wallet slogan propagation flow in this app. No grounded script path exists here. |
| TC-2474 Verify the label change on UI should "Google Pay" should now be displayed as "Google Wallet". | — | Blocked by repository mismatch: the app does not have an e-card landing screen or a Google Pay to Google Wallet label transition. No grounded script path exists here. |
| TC-2475 Verify, In the PWA application Google pay should replace with Google wallet | — | Blocked by repository mismatch: this repository has no PWA home screen or add-to-home-screen wallet UI. No grounded script path exists here. |
| TC-2476 Verify, In the Ecard landing screen Google pay should replace with Google wallet when the user switch the langauge english to mexico | — | Blocked by repository mismatch: the codebase has no language switch on an e-card landing screen. No grounded script path exists here. |
| TC-2495 Check for offer Message displayed | — | Blocked by repository mismatch: there is no uploaded campaign data or membership-number offer message screen in this app. No grounded script path exists here. |
| TC-2496 Check for Message label is in Bold font | — | Blocked by repository mismatch: this app has no offer message label or font styling flow. No grounded script path exists here. |
| TC-2497 Check for user can change offer message language depend on market | — | Blocked by repository mismatch: there is no market-driven offer-message language toggle in the Splitwise app. No grounded script path exists here. |
| TC-2499 Check for offer message can be send for androi/apple/gpay or all | — | Blocked by repository mismatch: the repository does not model device/provider targeting for offer messages. No grounded script path exists here. |
| TC-2500 Check for Campaign managment screen is displayed | — | Blocked by repository mismatch: the app does not expose a Campaign Management screen. The implemented home page is the Splitwise dashboard at `/`. |
| TC-2501 Check for Market name and Code displayed in Campaign Management screen | — | Blocked by repository mismatch: there is no campaign market-name/code table on any route in this app. No grounded script path exists here. |
| TC-2502 Check for 'Click here to Login' button is present in Camapaign Management screen | — | Blocked by repository mismatch: there is no 'Click here to Login' campaign-management button in this codebase. No grounded script path exists here. |
| TC-2503 Check for Camapaign management Home screen is displayed | — | Blocked by repository mismatch: the app does not implement Microsoft-authenticated campaign-management home screen login. No grounded script path exists here. |
| TC-2504 Check for the Ui of Home screen | — | Blocked by repository mismatch: the Splitwise dashboard is not a campaign home screen and does not contain the requested header menus or logout icon layout. No grounded script path exists here. |
| TC-2505 Check for the Campaign table | — | Blocked by repository mismatch: there is no campaign table with the requested columns in this app. No grounded script path exists here. |
| TC-2506 Check for columns of campaign are sortable | — | Blocked by repository mismatch: the repo has no campaign-table sorting UI to exercise. No grounded script path exists here. |
| TC-2507 Notifcation should be on when the user installed the app , and open it | — | Blocked by repository mismatch: the app does not expose any notification toggle, install state, or app-kill flow. No grounded script path exists here. |
| TC-2508 Check for Upload Campaign screen is displayed | — | Blocked by repository mismatch: there is no Upload Campaign screen in this Splitwise app. No grounded script path exists here. |
| TC-2509 Check for user can Upload campaign | — | Blocked by repository mismatch: the app does not implement CSV campaign upload. No grounded script path exists here. |
| TC-2510 Check for duplicate campaign name csv file will not upload | — | Blocked by repository mismatch: the repository has no campaign import pipeline or duplicate-campaign validation. No grounded script path exists here. |
| TC-2511 Check for uploaded campaign data will display in campaign table | — | Blocked by repository mismatch: there is no campaign table to update after upload in this app. No grounded script path exists here. |
| TC-2512 Check for user can stop campaigns | — | Blocked by repository mismatch: the Splitwise app has no stop-campaign icon, confirm dialog, or stopped status column. No grounded script path exists here. |
| TC-2515 Check for user can't add duplicate card of same membership | — | Blocked by repository mismatch: the app does not manage wallet cards or duplicate card prevention. No grounded script path exists here. |
| TC-2516 Check the Ikea family card should be in blue colour | — | Blocked by repository mismatch: there is no Apple Wallet prompt or Ikea card styling in this codebase. No grounded script path exists here. |
| TC-2522 Verify ,Ui of the wallet screen when the user added the card Ikea logo should be present Ikea family and loyality program content should be present | — | Blocked by repository mismatch: the repository does not implement wallet UI, card rendering, or Ikea branding. No grounded script path exists here. |
| TC-2524 Verify , Card should be readable | — | Blocked by repository mismatch: the app has no card readability flow or wallet add-to-wallet interaction. No grounded script path exists here. |
| TC-2531 Verify , once the user click on 'Add to google wallet' , user should redirect to 'Google wallet' screen where he can able to add the cart or open the cart | — | Blocked by repository mismatch: there is no Google Wallet redirect from a landing screen in this app. No grounded script path exists here. |
| TC-2536 Check for login of the user | — | Blocked by repository mismatch: the app does not have an invite-link flow that opens an IKEA OTP screen. No grounded script path exists here. |
| TC-2539 Check for language change on OTP screen | — | Blocked by repository mismatch: there is no OTP screen language dropdown in this codebase. No grounded script path exists here. |
| TC-2541 Ensure that the membership card number is masked correctly (e.g., showing only the last 4 digits, like **** **** **** 1234). | — | Blocked by repository mismatch: the repository does not implement a membership card, masked number, or wallet details page. No grounded script path exists here. |
| TC-2543 Active member can open Membership Card from home screen and see masked number plus QR code | — | Blocked by repository mismatch: this app only supports Splitwise member balances and expenses, not a membership card with QR code and masked number. No grounded script path exists here. |

## Risks

- The provided cases reference a campaign-management / mobile-wallet product, but the repository implements a Splitwise clone with login, groups, expenses, balances, settlements, activity, and a balances API.
- No setup can be grounded for OTP, campaign upload, PWA, Google Wallet, or membership-card behavior because those routes, forms, and tables do not exist in the current codebase.
- The only seeded data in this repository are Splitwise users, friendships, and an optional API token; groups and expenses are created by tests or ADIS setup data, not by the baseline seed.

## The plan as the agent wrote it

```json
{
  "cases": [
    {
      "approach": "Blocked by repository mismatch: this app only exposes Splitwise routes and tables, not campaign upload screens or CardNumber validation logic. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2438
    },
    {
      "approach": "Blocked by repository mismatch: there is no OTP screen, Singapore market flow, or validation state in this app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2439
    },
    {
      "approach": "Blocked by repository mismatch: the codebase has no invitation link, OTP text transformation, or alpha-numeric DDMMYY handling. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2454
    },
    {
      "approach": "Blocked by repository mismatch: the app does not implement invitation, membership, card, cache-clearing, or OTP replay flows. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2458
    },
    {
      "approach": "Blocked by repository mismatch: there is no invite-driven OTP flow or landing home screen in this Splitwise app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2459
    },
    {
      "approach": "Blocked by repository mismatch: this codebase has no mobile web browser compatibility flow for the requested app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2460
    },
    {
      "approach": "Blocked by repository mismatch: the app only covers Splitwise sign-in, groups, expenses, balances, and settle-up, not browser-specific relogin behavior. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2461
    },
    {
      "approach": "Blocked by repository mismatch: there is no PWA blank-card state or cache-refresh behavior implemented in this repository. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2462
    },
    {
      "approach": "Blocked by repository mismatch: this app has no PWA card/app loading screen or wallet data display. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2463
    },
    {
      "approach": "Blocked by repository mismatch: there is no relogin page UI in the Splitwise app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2464
    },
    {
      "approach": "Blocked by repository mismatch: the repository does not contain invite, Google Wallet, or link-redirect flows. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2465
    },
    {
      "approach": "Blocked by repository mismatch: the app has no add-to-wallet flow or slogan rendering beneath a wallet action. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2467
    },
    {
      "approach": "Blocked by repository mismatch: there is no PWA slogan area or add-to-wallet screen in this codebase. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2468
    },
    {
      "approach": "Blocked by repository mismatch: the Splitwise app does not integrate with Google Wallet or expose an e-card name. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2472
    },
    {
      "approach": "Blocked by repository mismatch: there is no wallet slogan propagation flow in this app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2473
    },
    {
      "approach": "Blocked by repository mismatch: the app does not have an e-card landing screen or a Google Pay to Google Wallet label transition. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2474
    },
    {
      "approach": "Blocked by repository mismatch: this repository has no PWA home screen or add-to-home-screen wallet UI. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2475
    },
    {
      "approach": "Blocked by repository mismatch: the codebase has no language switch on an e-card landing screen. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2476
    },
    {
      "approach": "Blocked by repository mismatch: there is no uploaded campaign data or membership-number offer message screen in this app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2495
    },
    {
      "approach": "Blocked by repository mismatch: this app has no offer message label or font styling flow. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2496
    },
    {
      "approach": "Blocked by repository mismatch: there is no market-driven offer-message language toggle in the Splitwise app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2497
    },
    {
      "approach": "Blocked by repository mismatch: the repository does not model device/provider targeting for offer messages. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2499
    },
    {
      "approach": "Blocked by repository mismatch: the app does not expose a Campaign Management screen. The implemented home page is the Splitwise dashboard at `/`.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2500
    },
    {
      "approach": "Blocked by repository mismatch: there is no campaign market-name/code table on any route in this app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2501
    },
    {
      "approach": "Blocked by repository mismatch: there is no 'Click here to Login' campaign-management button in this codebase. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2502
    },
    {
      "approach": "Blocked by repository mismatch: the app does not implement Microsoft-authenticated campaign-management home screen login. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2503
    },
    {
      "approach": "Blocked by repository mismatch: the Splitwise dashboard is not a campaign home screen and does not contain the requested header menus or logout icon layout. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2504
    },
    {
      "approach": "Blocked by repository mismatch: there is no campaign table with the requested columns in this app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2505
    },
    {
      "approach": "Blocked by repository mismatch: the repo has no campaign-table sorting UI to exercise. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2506
    },
    {
      "approach": "Blocked by repository mismatch: the app does not expose any notification toggle, install state, or app-kill flow. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2507
    },
    {
      "approach": "Blocked by repository mismatch: there is no Upload Campaign screen in this Splitwise app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2508
    },
    {
      "approach": "Blocked by repository mismatch: the app does not implement CSV campaign upload. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2509
    },
    {
      "approach": "Blocked by repository mismatch: the repository has no campaign import pipeline or duplicate-campaign validation. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2510
    },
    {
      "approach": "Blocked by repository mismatch: there is no campaign table to update after upload in this app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2511
    },
    {
      "approach": "Blocked by repository mismatch: the Splitwise app has no stop-campaign icon, confirm dialog, or stopped status column. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2512
    },
    {
      "approach": "Blocked by repository mismatch: the app does not manage wallet cards or duplicate card prevention. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2515
    },
    {
      "approach": "Blocked by repository mismatch: there is no Apple Wallet prompt or Ikea card styling in this codebase. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2516
    },
    {
      "approach": "Blocked by repository mismatch: the repository does not implement wallet UI, card rendering, or Ikea branding. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2522
    },
    {
      "approach": "Blocked by repository mismatch: the app has no card readability flow or wallet add-to-wallet interaction. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2524
    },
    {
      "approach": "Blocked by repository mismatch: there is no Google Wallet redirect from a landing screen in this app. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2531
    },
    {
      "approach": "Blocked by repository mismatch: the app does not have an invite-link flow that opens an IKEA OTP screen. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2536
    },
    {
      "approach": "Blocked by repository mismatch: there is no OTP screen language dropdown in this codebase. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2539
    },
    {
      "approach": "Blocked by repository mismatch: the repository does not implement a membership card, masked number, or wallet details page. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2541
    },
    {
      "approach": "Blocked by repository mismatch: this app only supports Splitwise member balances and expenses, not a membership card with QR code and masked number. No grounded script path exists here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2543
    }
  ],
  "risks": [
    "The provided cases reference a campaign-management / mobile-wallet product, but the repository implements a Splitwise clone with login, groups, expenses, balances, settlements, activity, and a balances API.",
    "No setup can be grounded for OTP, campaign upload, PWA, Google Wallet, or membership-card behavior because those routes, forms, and tables do not exist in the current codebase.",
    "The only seeded data in this repository are Splitwise users, friendships, and an optional API token; groups and expenses are created by tests or ADIS setup data, not by the baseline seed."
  ],
  "setups": [],
  "summary": "The repository is a Splitwise app with /login, /groups, /activity, /groups/:id/balances, /groups/:id/settle, and /api/groups/:id/balances. All 44 selected cases target a different campaign-management / mobile-wallet product, so there is no grounded setup or route coverage for those flows in this codebase."
}
```
