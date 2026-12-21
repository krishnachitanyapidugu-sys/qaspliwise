<!-- adis-uuid: 253f1cd7-b732-4e2a-adb2-b435cc14e75a -->
# Plan for script batch #37

Made by the QA agent before any script was written (2026-12-21 07:45 UTC). Every script in the batch was written from it.

One Splitwise setup covers the only matching case; the other 49 cases describe a different product and have no corresponding route or model in this repository.

## Shared setups (1)

| Setup | Leaves | Runs after |
|---|---|---|
| `goa_trip_alice_bob_no_expenses` | Alice is the signed-in admin of a Trip group named Goa Trip, Bob is a member, and the group has no expenses or settlements yet. | — |

Not shared: every case that uses one carries that data in its own test data file, next to its script.

## Cases (50)

| Case | Runs after | Approach |
|---|---|---|
| TC-2435 Adding an expense works with a screen reader | `goa_trip_alice_bob_no_expenses` | Sign in, open the dashboard, activate the Goa Trip group card with the keyboard, then open Add expense and tab through the form fields and buttons. Assert the labels announced by the browser match the controls in `src/server.js`, and save a valid expense using the keyboard only. |
| TC-2438 Verify if CardNumber related validations are ignored while uploading campaign data | — | No matching route or data model exists in this Splitwise repository for campaign upload or CardNumber validation, so this case is out of scope here. |
| TC-2439 Verify that for singapore market if validation is shown by entering wrong OTP | — | No OTP screen exists in this app; the repository only exposes Splitwise routes such as `/login`, `/`, `/groups/:id`, `/activity`, `/groups/:id/balances`, `/groups/:id/settle`, and `/api/groups/:id/balances`, so this case is out of scope here. |
| TC-2454 Verify that OTP text changes should be changes based on the apha numeric ddmmyy format replace with 0 with o, 1 with i and 5 with s | — | The OTP text transformation described here is not implemented by this Splitwise app, and there is no corresponding route or database model in this repository. |
| TC-2455 Verify that for mock cards for service provider OTP is a DDMMYY format date format ,ensure today date should be work | — | This repository has no invite flow, OTP screen, or wallet card surface, so the case does not map to any route in the Splitwise app. |
| TC-2457 Verify that when the screen goes blank when the user has cleared the cache from the chrome browser. | — | Clearing cache and reinstalling a PWA are outside the scope of this Splitwise codebase; there is no PWA or invite route to automate here. |
| TC-2458 Verify , that user will be again with the OTP flow | — | There is no membership, card, or OTP flow in this repository, so this case has no matching route or model in the Splitwise app. |
| TC-2459 Verify , User will be able to enter the OTP | — | The app in this repository does not implement a relogin page or OTP flow, so the case is out of scope for Splitwise. |
| TC-2460 Ensure that new implementation link should work all the mobile web browser for android . | — | This repository is a server-rendered Splitwise app, not a mobile PWA implementation, so there is no route here for the browser compatibility behavior described by this case. |
| TC-2461 Ensure that new implementation link should work all the web browser ;like chrome | — | The described browser-specific relogin behavior is not present in this Splitwise app, which only exposes its expense and balance routes. |
| TC-2462 Ensure After clearing the cache, the user should not need to reinstall the card. The blank PWA issue should resolve automatically, and the card should refresh on its own. | — | There is no PWA cache-refresh flow in this repository, so this case has no matching Splitwise route or database state to plan against. |
| TC-2463 Ensure that PWA should be load with all the data | — | The app does not have a PWA shell or wallet data view, so there is no route in this Splitwise repository that can satisfy this case. |
| TC-2464 Verify the UI of Relogin page | — | The UI described here belongs to a different product; this Splitwise repository has no relogin page or blank-screen recovery flow. |
| TC-2465 Verify , below features should be redirect to the respective URL link . 1.memberlogin 2.benefits 3.offers 4.membership T&C. | — | This repository has no wallet-install or Google Pay flow, so the member-login, benefits, offers, and T&C redirects cannot be planned here. |
| TC-2466 Verify , Requested slogan changed has been updated in the PWA application and in the google wallet | — | Requested slogan changes in the PWA and Google Wallet are not part of this Splitwise app, so this case has no matching route. |
| TC-2467 Verify , after adding the card to the wallet ensure that slogan which is requested by client should be get display "El programa de lealtad para tu hogar" | — | The wallet slogan behavior described here is not implemented in this repository; the Splitwise app has no Google Wallet or card-add flow. |
| TC-2468 Verify , in the PWA application slogan change need to be update below the "add to wallet" Acumula puntos, obtén ahorros especiales, asiste a talleres, eventos y mucho más para ti. Empieza hoy a disfrutar de estos grandes beneficios exclusivos para miembro | — | There is no PWA slogan surface in this Splitwise codebase, so the text change described by this case is out of scope here. |
| TC-2472 Ensure that Ecard name should be changed to 'El Programma de lealtad que te recompensa todo el alno | — | This repository does not implement a Google Wallet e-card or card-name rendering flow, so there is no matching route to test. |
| TC-2473 Verify , slogan changes should get reflected in 'Google wallet ' as per the client request | — | The slogan-reflection behavior described here belongs to a different app; this Splitwise repository has no corresponding route or model. |
| TC-2474 Verify the label change on UI should "Google Pay" should now be displayed as "Google Wallet". | — | The label change from Google Pay to Google Wallet is not present in this Splitwise app, which only has sign-in, groups, expenses, balances, settle, and API routes. |
| TC-2475 Verify, In the PWA application Google pay should replace with Google wallet | — | The PWA label swap described here is not implemented in this repository, so there is no route or state in Splitwise to automate for it. |
| TC-2476 Verify, In the Ecard landing screen Google pay should replace with Google wallet when the user switch the langauge english to mexico | — | Language-switch behavior in an e-card landing screen is outside the scope of this Splitwise app and has no matching route here. |
| TC-2495 Check for offer Message displayed | — | The campaign upload and offer-message behavior described here does not exist in this Splitwise repository, so there is no matching route to plan against. |
| TC-2496 Check for Message label is in Bold font | — | There is no offer-message UI in this Splitwise app, so the bold-font assertion in this case belongs to a different codebase. |
| TC-2497 Check for user can change offer message language depend on market | — | Language selection for offer messages is not implemented in this repository, which only contains Splitwise group and expense flows. |
| TC-2499 Check for offer message can be send for androi/apple/gpay or all | — | Provider-specific campaign delivery is not part of this Splitwise app, so this case has no matching route or database model here. |
| TC-2500 Check for Campaign managment screen is displayed | — | Campaign Management is not implemented in this repository; the Splitwise app does not expose a CMT landing page. |
| TC-2501 Check for Market name and Code displayed in Campaign Management screen | — | Market names and codes are not rendered anywhere in this Splitwise app, so this case does not map to the available routes. |
| TC-2502 Check for 'Click here to Login' button is present in Camapaign Management screen | — | There is no Campaign Management screen in this repository, so the login button described here is out of scope. |
| TC-2503 Check for Camapaign management Home screen is displayed | — | Microsoft login for Campaign Management is not implemented in this Splitwise app, so this case has no matching route here. |
| TC-2505 Check for the Campaign table | — | The campaign table and its columns do not exist in this Splitwise repository, which only has group, expense, balance, and settle pages. |
| TC-2507 Notifcation should be on when the user installed the app , and open it | — | Notification toggles and app-install behavior are not part of this Splitwise app, so this case is outside the repository scope. |
| TC-2508 Check for Upload Campaign screen is displayed | — | The Upload Campaign screen is not present in this repository; there is no matching Splitwise route for it. |
| TC-2509 Check for user can Upload campaign | — | CSV campaign upload is not implemented in this Splitwise app, so this case has no corresponding route or model here. |
| TC-2510 Check for duplicate campaign name csv file will not upload | — | Duplicate campaign-name validation belongs to a different product; this Splitwise repository has no campaign upload path. |
| TC-2511 Check for uploaded campaign data will display in campaign table | — | The campaign table update flow described here is not part of this Splitwise codebase, so there is no route to automate. |
| TC-2512 Check for user can stop campaigns | — | Stopping campaigns and confirming a stop dialog are not implemented in this Splitwise repository. |
| TC-2515 Check for user can't add duplicate card of same membership | — | Duplicate e-card checks belong to a wallet app, not this Splitwise repository, which has no card-add flow. |
| TC-2516 Check the Ikea family card should be in blue colour | — | The Ikea family card styling described here is not part of this Splitwise app, so there is no matching route or state to plan against. |
| TC-2522 Verify ,Ui of the wallet screen when the user added the card Ikea logo should be present Ikea family and loyality program content should be present | — | The wallet UI described here is outside this repository; Splitwise does not implement Google Wallet card rendering. |
| TC-2524 Verify , Card should be readable | — | Card readability in Google Wallet is not a Splitwise feature, so this case has no matching route in the repository. |
| TC-2529 Check for 'Add to google wallet' button is present | — | The Add to Google Wallet button does not exist in this Splitwise app, which only renders group and expense controls. |
| TC-2530 Check for 'Add to google wallet' button clickability | — | There is no Google Wallet button in this repository, so clickability for that control cannot be automated here. |
| TC-2531 Verify , once the user click on 'Add to google wallet' , user should redirect to 'Google wallet' screen where he can able to add the cart or open the cart | — | Redirecting to Google Wallet after an invite flow is not part of this Splitwise app, so this case has no corresponding route. |
| TC-2532 Check for E-card landing page | — | The landing page described here belongs to a different product; this Splitwise repository has no e-card landing page or Save to phone button. |
| TC-2536 Check for login of the user | — | Invite-link login is not implemented in this Splitwise repository, which starts with the standard `/login` page instead. |
| TC-2539 Check for language change on OTP screen | — | Language switching on an OTP screen is not part of this Splitwise app, so the case is out of scope here. |
| TC-2540 Check for the defualt language | — | The default-language behavior on an OTP screen is not implemented in this repository; there is no OTP route to test. |
| TC-2541 Ensure that the membership card number is masked correctly (e.g., showing only the last 4 digits, like **** **** **** 1234). | — | Masked membership-card numbers are not a Splitwise feature, so this case has no route or database support in the repository. |
| TC-2543 Active member can open Membership Card from home screen and see masked number plus QR code | — | The home-screen membership card, masked number, and QR code described here are not implemented in this Splitwise app, which only exposes group and expense flows. |

## Risks

- The supplied case list mixes this Splitwise app with an unrelated OTP/campaign/wallet/PWA product. Only case 2435 maps to the routes and tables in this repository; the remaining cases need a different codebase.

## The plan as the agent wrote it

```json
{
  "cases": [
    {
      "approach": "Sign in, open the dashboard, activate the Goa Trip group card with the keyboard, then open Add expense and tab through the form fields and buttons. Assert the labels announced by the browser match the controls in `src/server.js`, and save a valid expense using the keyboard only.",
      "own_data": null,
      "setup_needs": [
        {
          "setup": "goa_trip_alice_bob_no_expenses"
        }
      ],
      "signs_in_as": "TEST_USERNAME",
      "test_case_id": 2435
    },
    {
      "approach": "No matching route or data model exists in this Splitwise repository for campaign upload or CardNumber validation, so this case is out of scope here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2438
    },
    {
      "approach": "No OTP screen exists in this app; the repository only exposes Splitwise routes such as `/login`, `/`, `/groups/:id`, `/activity`, `/groups/:id/balances`, `/groups/:id/settle`, and `/api/groups/:id/balances`, so this case is out of scope here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2439
    },
    {
      "approach": "The OTP text transformation described here is not implemented by this Splitwise app, and there is no corresponding route or database model in this repository.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2454
    },
    {
      "approach": "This repository has no invite flow, OTP screen, or wallet card surface, so the case does not map to any route in the Splitwise app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2455
    },
    {
      "approach": "Clearing cache and reinstalling a PWA are outside the scope of this Splitwise codebase; there is no PWA or invite route to automate here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2457
    },
    {
      "approach": "There is no membership, card, or OTP flow in this repository, so this case has no matching route or model in the Splitwise app.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2458
    },
    {
      "approach": "The app in this repository does not implement a relogin page or OTP flow, so the case is out of scope for Splitwise.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2459
    },
    {
      "approach": "This repository is a server-rendered Splitwise app, not a mobile PWA implementation, so there is no route here for the browser compatibility behavior described by this case.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2460
    },
    {
      "approach": "The described browser-specific relogin behavior is not present in this Splitwise app, which only exposes its expense and balance routes.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2461
    },
    {
      "approach": "There is no PWA cache-refresh flow in this repository, so this case has no matching Splitwise route or database state to plan against.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2462
    },
    {
      "approach": "The app does not have a PWA shell or wallet data view, so there is no route in this Splitwise repository that can satisfy this case.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2463
    },
    {
      "approach": "The UI described here belongs to a different product; this Splitwise repository has no relogin page or blank-screen recovery flow.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2464
    },
    {
      "approach": "This repository has no wallet-install or Google Pay flow, so the member-login, benefits, offers, and T&C redirects cannot be planned here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2465
    },
    {
      "approach": "Requested slogan changes in the PWA and Google Wallet are not part of this Splitwise app, so this case has no matching route.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2466
    },
    {
      "approach": "The wallet slogan behavior described here is not implemented in this repository; the Splitwise app has no Google Wallet or card-add flow.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2467
    },
    {
      "approach": "There is no PWA slogan surface in this Splitwise codebase, so the text change described by this case is out of scope here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2468
    },
    {
      "approach": "This repository does not implement a Google Wallet e-card or card-name rendering flow, so there is no matching route to test.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2472
    },
    {
      "approach": "The slogan-reflection behavior described here belongs to a different app; this Splitwise repository has no corresponding route or model.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2473
    },
    {
      "approach": "The label change from Google Pay to Google Wallet is not present in this Splitwise app, which only has sign-in, groups, expenses, balances, settle, and API routes.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2474
    },
    {
      "approach": "The PWA label swap described here is not implemented in this repository, so there is no route or state in Splitwise to automate for it.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2475
    },
    {
      "approach": "Language-switch behavior in an e-card landing screen is outside the scope of this Splitwise app and has no matching route here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2476
    },
    {
      "approach": "The campaign upload and offer-message behavior described here does not exist in this Splitwise repository, so there is no matching route to plan against.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2495
    },
    {
      "approach": "There is no offer-message UI in this Splitwise app, so the bold-font assertion in this case belongs to a different codebase.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2496
    },
    {
      "approach": "Language selection for offer messages is not implemented in this repository, which only contains Splitwise group and expense flows.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2497
    },
    {
      "approach": "Provider-specific campaign delivery is not part of this Splitwise app, so this case has no matching route or database model here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2499
    },
    {
      "approach": "Campaign Management is not implemented in this repository; the Splitwise app does not expose a CMT landing page.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2500
    },
    {
      "approach": "Market names and codes are not rendered anywhere in this Splitwise app, so this case does not map to the available routes.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2501
    },
    {
      "approach": "There is no Campaign Management screen in this repository, so the login button described here is out of scope.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2502
    },
    {
      "approach": "Microsoft login for Campaign Management is not implemented in this Splitwise app, so this case has no matching route here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2503
    },
    {
      "approach": "The campaign table and its columns do not exist in this Splitwise repository, which only has group, expense, balance, and settle pages.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2505
    },
    {
      "approach": "Notification toggles and app-install behavior are not part of this Splitwise app, so this case is outside the repository scope.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2507
    },
    {
      "approach": "The Upload Campaign screen is not present in this repository; there is no matching Splitwise route for it.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2508
    },
    {
      "approach": "CSV campaign upload is not implemented in this Splitwise app, so this case has no corresponding route or model here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2509
    },
    {
      "approach": "Duplicate campaign-name validation belongs to a different product; this Splitwise repository has no campaign upload path.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2510
    },
    {
      "approach": "The campaign table update flow described here is not part of this Splitwise codebase, so there is no route to automate.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2511
    },
    {
      "approach": "Stopping campaigns and confirming a stop dialog are not implemented in this Splitwise repository.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2512
    },
    {
      "approach": "Duplicate e-card checks belong to a wallet app, not this Splitwise repository, which has no card-add flow.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2515
    },
    {
      "approach": "The Ikea family card styling described here is not part of this Splitwise app, so there is no matching route or state to plan against.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2516
    },
    {
      "approach": "The wallet UI described here is outside this repository; Splitwise does not implement Google Wallet card rendering.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2522
    },
    {
      "approach": "Card readability in Google Wallet is not a Splitwise feature, so this case has no matching route in the repository.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2524
    },
    {
      "approach": "The Add to Google Wallet button does not exist in this Splitwise app, which only renders group and expense controls.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2529
    },
    {
      "approach": "There is no Google Wallet button in this repository, so clickability for that control cannot be automated here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2530
    },
    {
      "approach": "Redirecting to Google Wallet after an invite flow is not part of this Splitwise app, so this case has no corresponding route.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2531
    },
    {
      "approach": "The landing page described here belongs to a different product; this Splitwise repository has no e-card landing page or Save to phone button.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2532
    },
    {
      "approach": "Invite-link login is not implemented in this Splitwise repository, which starts with the standard `/login` page instead.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2536
    },
    {
      "approach": "Language switching on an OTP screen is not part of this Splitwise app, so the case is out of scope here.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2539
    },
    {
      "approach": "The default-language behavior on an OTP screen is not implemented in this repository; there is no OTP route to test.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2540
    },
    {
      "approach": "Masked membership-card numbers are not a Splitwise feature, so this case has no route or database support in the repository.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2541
    },
    {
      "approach": "The home-screen membership card, masked number, and QR code described here are not implemented in this Splitwise app, which only exposes group and expense flows.",
      "own_data": null,
      "setup_needs": [],
      "signs_in_as": null,
      "test_case_id": 2543
    }
  ],
  "risks": [
    "The supplied case list mixes this Splitwise app with an unrelated OTP/campaign/wallet/PWA product. Only case 2435 maps to the routes and tables in this repository; the remaining cases need a different codebase."
  ],
  "setups": [
    {
      "key": "goa_trip_alice_bob_no_expenses",
      "body": {
        "spec": {
          "rows": [
            {
              "alias": "bob",
              "scope": "SHARED",
              "table": "users",
              "values": {
                "name": "Bob Iyer",
                "email": "bob.iyer@example.com"
              },
              "unique_marker": [
                "email"
              ]
            },
            {
              "refs": {
                "created_by": "@alice.id"
              },
              "alias": "goa_trip",
              "scope": "SHARED",
              "table": "expense_groups",
              "values": {
                "name": "Goa Trip",
                "group_type": "TRIP"
              }
            },
            {
              "refs": {
                "user_id": "@alice.id",
                "group_id": "@goa_trip.id"
              },
              "alias": "alice_admin",
              "scope": "SHARED",
              "table": "group_members",
              "values": {
                "role": "ADMIN"
              }
            },
            {
              "refs": {
                "user_id": "@bob.id",
                "group_id": "@goa_trip.id"
              },
              "alias": "bob_member",
              "scope": "SHARED",
              "table": "group_members",
              "values": {
                "role": "MEMBER"
              }
            }
          ],
          "actors": [
            {
              "alias": "alice",
              "match": {
                "email": "${TEST_USERNAME}"
              },
              "table": "users"
            }
          ],
          "params": [
            {
              "key": "GROUP_ID",
              "from": "@goa_trip.id"
            },
            {
              "key": "GROUP_NAME",
              "from": "@goa_trip.name"
            }
          ]
        }
      },
      "kind": "DB_SEED",
      "name": "Goa trip with Alice and Bob",
      "needs": [],
      "inputs": [],
      "outputs": [
        {
          "key": "GROUP_ID",
          "from": "@goa_trip.id"
        },
        {
          "key": "GROUP_NAME",
          "from": "@goa_trip.name"
        }
      ],
      "lifetime": "PER_CASE",
      "description": "Alice is the signed-in admin of a Trip group named Goa Trip, Bob is a member, and the group has no expenses or settlements yet."
    }
  ],
  "summary": "One Splitwise setup covers the only matching case; the other 49 cases describe a different product and have no corresponding route or model in this repository."
}
```
