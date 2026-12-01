---
title: "Switching LocalShout's Google Play account to Organisation: the click-by-click script"
date: 2026-12-01
description: "Switching LocalShout's Google Play account to Organisation: the click-by-click script"
tags: [localshout, report]
public: false
---

*Report — a research report (2026-12-01), published to cairn by the dispatch flow. Reference material, not a daily reflection.*

## Summary
**Convert in place. You need the D-U-N-S number, which you already hold. Google does not say a converted account is exempt from the 12-tester / 14-day rule.** The rule names only personal accounts created after 13 November 2023 [2]. I expect it to stop applying after the switch, but that is my reading. Until Production is unlocked in Console, keep planning for 12 testers. Google's pages that I read give no review time for the organisation check [1][3].

The conversion is **one-way** [1]. These clicks come from Google's help pages, read on 1 Dec 2026. I have not seen your Console, so a label on screen may differ.

## From prior context
- The 3 Nov note, *Google Play account type: personal or organisation* [8], records the account as **Personal**, with developer name "Fourfold Media" and Production behind "Apply for production". It names Fourfold Media Ltd, company no. 07010590.
- Errand *Convert the Google Play account to Organisation* [9] records the **D-U-N-S number as already held** (bought February 2026 for Apple; your confirmation, 8 Nov). The number is in that errand's attributes. No lookup is needed.
- On 30 Nov you took "lean Organisation, unless 12+ testers for 14 days are already lined up" [10].

## Walk-in script
Sign in as the **account owner**; only the owner can make these changes [1].

### Before you sign in
Have these ready:
- **D-U-N-S number**, from the errand [9].
- **The D&B record.** Its legal name and address must **exactly match** the payments profile [4]. Compare it with Companies House before you start. If D&B is wrong, correct it first.
- **Company document:** certificate of incorporation **or** VAT registration certificate [5].
- **Your photo ID**, as the company's authorised representative (a director qualifies): passport, driving licence, identity card or residence card. It must be valid, in colour, clear and not a photocopy [5].
- All names and addresses on the documents must match the payments profile [5].
- **Website:** https://fourfoldmedia.uk. On 1 Dec it loaded and showed the company name and number.
- **Organisation phone number**, plus an email and phone for Google to contact you, and an email and phone to show **publicly** on Play [1].

### Step 1: clear pending warnings
1. Open Play Console and stay on **Home**.
2. Complete every pending verification warning. The account must be fully verified, with none showing, before you convert [1].
3. On 3 Nov there was a "Start Android developer verification" card [8]. I could not check whether it is still there. If it asks you to register the package: **Android developer verification** page → **Package names** tab → **Register package name** → enter `uk.co.localshout.app` and a friendly name → **Next** → **Select key** → pick the listed fingerprint → **Add key** [7]. If your key is not listed, follow the page's request route [7]. If the package already shows as registered, skip this.

### Step 2: prepare Search Console
1. Open Google Search Console, preferably with the **same Google account** as Play Console.
2. If fourfoldmedia.uk is not already a property there, add it and complete Search Console's ownership check [6].

With the same account, Play's association request is approved automatically. Otherwise the Search Console owner gets an email and notification and must approve it [6].

### Step 3: verify the website in Play Console
1. **Manage account → Account details → About you** tab [1].
2. Enter `https://fourfoldmedia.uk` as the organisation website and save [1].
3. Click **Send verification request** [1].
4. Wait for the confirmation. **Change account type** becomes available only after the website is verified [1].

### Step 4: change the type and create the payments profile
1. On **About you**, click **Change account type** [1].
2. Click **Create or Select payments profile** [1].
3. Select an existing organisation profile only if its details are correct. Otherwise click **Create new payments profile** [1]. You cannot change account type or D-U-N-S on an existing profile [1], so don't try to edit the personal one.
4. Enter the **D-U-N-S number** [1], with the legal name and address exactly as D&B has them [4].
5. **Organisation type:** Company/business [1].
6. **Organisation size:** choose the true band (1-10 if that is right) [1].
7. Enter the **organisation phone number** [1].
8. **Contact details for Google** (private): email and phone, each verified by one-time code [1][3].
9. **Developer email and phone** (shown on the store listing): each verified by one-time code [1]. Choose a number you are happy to publish.

Phone verification waits until identity and website verification are complete [3]. If it is blocked, check Home for what is pending.

This is the **identity** payments profile. Google treats the merchant profile used for earning money as a separate thing, although the two can be the same [1].

### Step 5: verify the organisation, if asked
1. Check **About you / Account details** for the verification status [1].
2. Upload what it asks for: expect the company document and your photo ID [3][5].
3. Wait for the outcome by email [1].

Unsupported documents are the main cause of failed verification, Google says [5].

### Step 6: link the profile (do not skip this)
1. After the profile is verified, return to **Manage account → Account details → About you** [1].
2. Click **Link your payments profile to your developer account** [1].
3. Click **Confirm and save**. This completes the one-way switch [1].

### Step 7: trader declaration (same tab)
1. On **About you**, follow the trader-status prompts and declare for the account [11].
2. If you declare **trader**: select the app → **Monitor and improve → Policy and programmes → App content** → confirm its trader status. You must also self-certify and give a **Terms of Service link** for the app [11].

The deadline is **1 February 2027** [11]. LocalShout run as a company's business points to trader. Google lists business setup and holding a D-U-N-S among the criteria, but it gives no legal determination [11]. The declaration is yours to make.

### Step 8: check the testing gate
1. Open the LocalShout app. Look at **Test and release → Production** and at the **Dashboard** [2].
2. **Production usable, with no testing requirement:** record that the gate lifted.
3. **Production still disabled or testing still required:** check again after 72 hours (my suggested recheck). Start the closed test without waiting if testers and app setup are ready. If it is still locked at the recheck, ask Play support.
4. Record the result in the 3 Nov note and E1.

**Correction to the 3 Nov note and the errand:** Google's 72 hours is **not** a published time for Production to unlock. It says to wait at least 72 hours after the switch **before submitting any new apps**, so account details sync and you avoid needless rejections [1]. LocalShout is already in Console, but the page does not say whether a new release of it is affected. I would hold any submission for review for those 72 hours.

## What becomes public
For an organisation account Google shows the **legal name, D-U-N-S number, legal address, developer email and developer phone** [4]. Check you are happy with the address and phone before step 4.

## How long it takes

| Stage | Time |
|---|---|
| Your hands-on work | About 30–60 minutes (my estimate; excludes fixing records) |
| D-U-N-S | None, already held [9]. A new one can take up to 30 days [4] |
| Website approval | Automatic with the same Google account; otherwise when the owner approves [6]. No time stated |
| Organisation verification | No time stated on the pages read [1][3]. Don't promise a date |
| After linking | At least 72 hours before submitting new apps [1] |
| If the test still applies | 14 continuous days [2], then production review, usually 7 days or less, sometimes longer [2] |

## The 12-tester rule
| Question | What Google says |
|---|---|
| Who it covers | Personal accounts created after 13 November 2023 [2] |
| Requirement | At least 12 testers opted in to a **closed** test continuously for the 14 days before you apply [2] |
| Is an organisation account exempt? | The testing page's scope does not include organisation accounts [2]. I found no explicit "exempt" statement on it |
| Does a **converted** account escape it? | Not addressed on the conversion or testing pages [1][2] |

**Tester count for planning: 12 until Console shows otherwise; 0 for this Play rule if the gate lifts.** This does not change LocalShout's separate C3 requirement for 5 people using it twice in 14 days [12]. I found blogs that disagree about conversion and no report that settles whether the gate lifts.

## Recommendation
**Convert, starting with steps 1–3.** You already have the D-U-N-S and the website, and conversion could remove at least two weeks of testing from the launch path. The costs: it cannot be undone [1], and your business address and phone become public [4]. Keep recruiting testers while it processes, so a gate that stays costs less time. C3 needs real users anyway [12].

Keep one account errand. Use *Convert the Google Play account to Organisation* [9], which has the D-U-N-S, and retire the duplicate *Switch the Play developer account to Organisation, or decide to stay Personal* [10]. I have not changed either one, or the 3 Nov note.

## Sources
1. [Update developer identity details](https://support.google.com/googleplay/android-developer/answer/16260648): conversion clicks, D-U-N-S, 72 hours, one-way.
2. [Testing requirements for new personal accounts](https://support.google.com/googleplay/android-developer/answer/14151465): scope, 12 testers, 14 days, production access.
3. [Verify your developer identity information](https://support.google.com/googleplay/android-developer/answer/10841920): organisation documents, phone verification order.
4. [Information required to create a developer account](https://support.google.com/googleplay/android-developer/answer/13628312): D&B match, public details, D-U-N-S timing.
5. [Acceptable verification documents](https://support.google.com/googleplay/android-developer/answer/15633622): UK documents (the United Kingdom selection).
6. [Verifying your website](https://support.google.com/googleplay/android-developer/answer/13205715): Search Console approval.
7. [Register package names](https://support.google.com/googleplay/android-developer/answer/16761053): Android developer verification clicks.
8. localshout-next, [`docs/live/2026-11-03-play-account-type.md`](https://github.com/marvinbarretto/localshout-next/blob/master/docs/live/2026-11-03-play-account-type.md).
9. Errand `lse_22b6468a`, *Convert the Google Play account to Organisation*.
10. Vault note `note_bf25d15c` (30 Nov answer) and duplicate errand `lse_bf987683`.
11. [Trader status declaration](https://support.google.com/googleplay/android-developer/answer/17594752).
12. Recon `RC-projects-2026-12-01-1` (projects-recon notebook); localshout-next `docs/launch-readiness.md` for E1.

