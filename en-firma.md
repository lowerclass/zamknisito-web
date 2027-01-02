# Lock down your business

**Who this is for:** Small businesses without their own IT person. Attackers now try doors automatically and do not care how big you are. In my view, this should hold in every one of them.

## Start here: five steps

1. **Introduce call-backs for money (today).** Check a changed bank account or an unusual payment by calling a number you already have.
2. **Tell people who to call (today).** One name and one phone number for the moment something goes wrong.
3. **Remove access for people who left (this week).** Email, shared files, social media and the till.
4. **Turn on a second authentication step for everyone's email (this month).** Start with yourself, finance and administrators.
5. **Disconnect apps nobody knows (this month).** Every connected app holds a key to your mail and files.

Always true: **When it is about money or access and someone rushes you, hang up and call back on a number you already have.**

# 1. Set up the business

You do most of this once. After that, a short check every quarter is enough.

## Sign-in and passwords

Company email opens everything else. A scammer needs only one account.

### Turn on a second authentication step for everyone

**Why:** someone who steals only a password does not get in.

1. Start with the people who can do the most: management, finance, administrators and assistants.
2. Give them a passkey, which means signing in with a fingerprint or face. It does not work on a fake page.
3. For the others, an authenticator app is enough to begin with. Keep text-message codes only where a service offers nothing better.
4. Announce a date after which nobody signs in without a second authentication step. That includes you.
5. Continue with other systems: accounting, customer database, social media, domain and website.

**How you know it works:** the administrator shows you a list of people and every one of them has it turned on.

### Enforce it in Google Workspace

**Who it is for:** companies with their business email at Google. You need a super administrator account.

1. Open admin.google.com and go to Security → Authentication → 2-Step Verification.
2. Allow it and give people a few days to set it up.
3. Use the reports to see who does not have it yet. The data can be up to two days old.
4. Only then turn on [enforcement](https://knowledge.workspace.google.com/admin/security/deploy-2-step-verification?hl=en-GB). If you ban text-message codes at the same time, warn the people who use them. Otherwise they will be locked out.

**Careful:** have at least two administrators. If one loses a phone, the other lets them back in.

### Get rid of shared passwords

**Why:** when five people know one password, you cannot tell who signed in, and you have to change it whenever one of them leaves.

1. Give everyone their own account.
2. Where that is not possible, such as on social media, keep the password in a shared folder in a password manager.
3. Never send a password by email or message.

**How you know it works:** no password is in a spreadsheet, on a sticky note or in a group chat.

## Who can access what

Everyone should see only what they need for their work. This is not about distrust. The less one account can do, the smaller the damage when someone steals it.

### When someone leaves

1. Keep a list of who has access to what. A simple table without passwords will do.
2. On the day they leave, go through the list and remove everything: email, files, chat, till, social media and remote access.
3. Change the passwords they knew.
4. Hand their files and automations over to someone else.

**How you know it works:** nobody who no longer works for you is on the list of accounts.

### Tidy up shared files

**Why:** an “anyone with the link” address also works for a person it was forwarded to by mistake.

1. Share internal files with a specific email address.
2. Go through folders with contracts, payroll and customers. Remove public links from them.
3. Repeat it every quarter.

**How you know it works:** open a link to a sensitive folder in a private window. It must not let you in.

### Have fewer administrators

An administrator can do everything in a system, so it is the most valuable account for an attacker. Two are enough. For everyday work they should use a different account.

## Connected apps

When someone taps “Allow access to Google”, they give another company a key. It works without a password and without a second authentication step until someone revokes it.

### Why one app is enough

In April 2026, a large technology company called Vercel announced that attackers had got into its internal systems. One of its employees had connected a small AI tool to the company Google account. Attackers broke into the maker of that tool and [took over the employee's account through its permission](https://vercel.com/kb/bulletin/vercel-april-2026-security-incident.md).

The employee did nothing unusual. They just wanted to make their work easier.

### Keep a list of approved apps

1. Ask people what they have connected and what they really need.
2. Write the approved apps down. Next to each one, note who is responsible for it.
3. Disconnect the rest. In Google Workspace, an administrator [can see and restrict them](https://support.google.com/a/answer/13152743) in one place.
4. Do the same with browser extensions.
5. Disconnect anything nobody has used for three months.

**Careful:** first the list, then the restriction. The other way round, the apps you need stop working too.

**How you know it works:** only apps on the list can reach your mail and files.

## Computers, network and backups

Attackers usually look for what has been forgotten: an old website, a router with a factory password or a computer without updates.

### Updates and a lost computer

1. Turn on automatic updates on computers, phones and browsers. On phones they can arrive [several weeks late](https://macrumors.com/2022/03/30/apple-explains-why-ios-auto-updates-later), so have everyone install an important fix by hand within two days.
2. Turn on disk encryption and a screen lock within five minutes.
3. Work out in advance how to erase a lost device remotely.

**How you know it works:** pick one computer at random and check all three things on it.

### Antivirus on computers

1. Every computer runs one antivirus. Start with the one already built into [Windows](https://support.microsoft.com/en-US/Windows/Security/windows-security/stay-protected-with-the-windows-security-app) or [the Mac](https://support.apple.com/en-in/guide/security/sec469d47bd8/web). [Do not run two at once](https://ncsc.gov.uk/collection/device-security-guidance/policies-and-settings/antivirus-and-other-security-software).
2. People work in an ordinary account without administrator rights. That way the antivirus cannot be turned off with one click.
3. Decide who to call when the antivirus finds something. Until then, take the computer off the network.

**How you know it works:** on a computer picked at random, protection is on and its user knows who to call.

### Wi-Fi and things on your network

1. Guests have their own wi-fi, separate from the office and the till.
2. The router, cameras and smart plugs do not use a factory password.
3. A supplier gets remote access only for the duration of a repair.

**How you know it works:** you cannot see the company printer from the guest wi-fi.

### Backups that survive an attack

1. Back up accounting, contracts and customers.
2. Keep at least one backup where nobody can reach it from an ordinary account.
3. Twice a year, really try to restore something from it.

**How you know it works:** you know the date of the last test. A backup nobody has tried is only a hope.

## AI in the business

Using AI in a business is possible and makes sense. What matters is what people put into it and what it may do on its own.

### What may go into AI

Sort your data into four groups. When someone is not sure, the stricter one applies.

- **Public.** Website copy, press releases. May go into any approved tool.
- **Internal.** Meeting notes, plans. Only through a company account that does not learn from your data.
- **Sensitive.** Contracts, budgets, personal data. Only into a tool you have explicitly allowed for it, with a data processing agreement in place.
- **Forbidden.** Passwords, codes, banking details, copies of IDs, health data. Nowhere.

**Example:** meeting notes are internal. If they contain a single password, they belong to the forbidden group. Delete the password and change it.

### An assistant that acts on its own

**Why:** an AI assistant cannot reliably tell an instruction from you apart from text in a stranger's email. The UK's cyber security agency writes that this [may never be fully solved](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection).

Ask three things. Does it see our data? Does it read messages from strangers? Can it send something out? If the answer is yes three times, a person confirms every message it sends.

- **On its own it may:** read, sort, summarise and prepare drafts.
- **With confirmation:** send messages out, publish, change prices, delete.
- **Never:** pay, change bank account numbers, passwords or access.

**How you know it works:** every assistant has one responsible person who can turn it off within five minutes.

### Before you connect a new tool

1. What do we need it for, and is something we already have not enough?
2. Who is responsible for it?
3. Which data will it see?
4. Does it learn from them? Where are they stored and how do we delete them?
5. Is reading enough, or does it also want to write and send?
6. How do we turn it off quickly?

If you do not know the answer to one of these, do not connect it.

### What you have to disclose

Since 2 August 2026, [there is a duty in the European Union](https://mpo.gov.cz/cz/rozcestnik/pro-media/tiskove-zpravy/pravidla-pro-oznacovani-obsahu-vygenerovaneho-nebo-upraveneho-umelou-inteligenci-se-blizi--293857/) to make it clear to people that they are writing or talking to AI. Realistic video, sound or images that look real but are not must also be visibly labelled. Discuss the details with a lawyer.

# 2. Scams on businesses

Technology will not help here. An agreement that everyone knows, and that applies to the boss too, will.

## Fake payments

The attacker does not have to break into anything. One person in a hurry who wants to please the boss or a supplier is enough.

### The fake boss

**What it looks like:** the accountant gets an email or a call from “the director”. The payment has to go out right now and nobody should know about it. A company in the Czech city of Zlín [lost about CZK 761,000 this way](https://www.mesec.cz/clanky/falesny-sef-vas-pozada-o-platbu-firmy-tak-prichazeji-i-o-desitky-milionu/) in 2025.

1. Hang up, or do not reply to that email.
2. Call the boss on the number you already have in your contacts.
3. Two people approve an unusual payment. The second is someone who did not receive the request.
4. If nobody can be reached, the payment waits.

**A rule with no exceptions:** a voice is not proof. AI can imitate it from a short recording.

### A changed account number on an invoice

**What it looks like:** a supplier you have worked with for years writes to you. They just have a new account. The invoice, the amount and the date are right.

1. Do not reply to the email. If the scammer is inside the mailbox, they will be the one who answers.
2. Call the supplier on the number from the contract, not from the invoice.
3. A second person confirms the change, and only then is the account updated.

**How you know it works:** every account change has a note saying who called, whom and when.

### Make your people a promise

Tell everyone in the company this sentence and keep it:

**“I will never ask you for a payment, an account change or access by a call or message alone.”**

Add a second one: nobody gets into trouble for a delay caused by checking. Not even when the request was genuine.

## People and partners

Rules nobody knows protect nobody. They have to fit on one page.

### Ten rules for the notice board

1. I sign in to every work account in two steps.
2. I never tell anyone a sign-in code and never forward it.
3. Every account has a different password, kept in a password manager.
4. When it is about money, access or urgency, I call back on a number we already have.
5. I connect only approved apps to company accounts.
6. I put only permitted data into AI.
7. AI does not approve, pay or send anything out without a person.
8. I install updates right away.
9. I share files with a specific email address.
10. When something happens, I call right away. Even if the mistake was mine.

Feel free to copy them. The last rule works only if nobody is punished for reporting quickly.

### A half-hour training

1. Five minutes: one real story and the rules.
2. Ten minutes: everyone turns on the second authentication step on the spot. Be ready for older phones.
3. Ten minutes: read out three scam situations and let people say what they would do. A fake boss, fake support, a fake police officer.
4. Five minutes: everyone saves the number to call.

**How you know it works:** a month later, ask three people at random who they would call. They answer at once.

### Temporary staff and the till

Someone alone on a shift needs one sentence. Put it next to the till:

**“I do not pay, refund or install anything over the phone. I call my manager.”**

### Tell your suppliers and customers

A scammer can pretend to be you too. Send your partners this message:

“If you ever get a message from us about a new bank account, always check it by calling the number you already have. Do not pay to a new account without checking.”

## Our business was attacked, what now?

Call, do not write. The attacker may be reading your email. With money, minutes matter.

### Money has gone out

1. **Call the bank right away** and ask them to stop the payment.
2. **Report it to the police.**
3. **Delete nothing.** Save emails, invoices and numbers.
4. Find out whether someone is inside the company mail. Scammers often read for weeks and wait for the right invoice.

### Someone is in a company account

1. The administrator signs the account out of all devices and changes the password.
2. They revoke connected apps and turn off automations that use the account.
3. They check forwarding and filters in the mailbox.
4. Disconnect the affected computer from the internet, but do not turn it off. Traces remain in it.
5. Call the people the attacker may have written to in your name.

### Personal data leaked

1. Write down when you found out. The deadline runs from that moment.
2. Call a lawyer right away.
3. In the Czech Republic and the rest of the EU, a leak is reported to the authority [within 72 hours where possible](https://portal.gov.cz/sluzby-vs/S30277). It does not have to be reported when [a risk to people is unlikely](https://mv.gov.cz/gdpr/zabezpeceni-osobnich-udaju).
4. Prepare a message for the people affected. Say what leaked and what they should do.

### A computer or phone is lost

1. Lock or erase it remotely.
2. Sign it out of all accounts.
3. Change the passwords that were saved on it.
4. Find out whether it held personal data. If so, continue with the guide above.

### Computers are encrypted and someone wants a ransom

1. Disconnect the computers from the network, but do not turn them off.
2. Call a security expert and the police.
3. Do not pay without advice. Paying does not guarantee that you get your data back.
4. Check your backups before you connect them to the network again.

### Once things are calm

Within a week, write down on one page what happened, what you changed and who will look after it. Once a year, try such a day as an exercise. It takes an hour.

## Sources

The content is current as of 1 January 2027. The deadlines and the rule of two approvers are my recommendations, not something the law prescribes. The exceptions are reporting a personal data leak and labelling AI. Check with a lawyer whether cyber security law applies to your company.

- AI attacks: [Czech cyber security agency report, 18 December 2026, in Czech](https://nukib.gov.cz/download/publikace/analyzy/Rizika-autonomni-AI-analyza.pdf), [the Vercel case](https://vercel.com/kb/bulletin/vercel-april-2026-security-incident.md), [the UK agency on planted instructions for AI](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection)
- Payments: [Měšec.cz on the fake boss, in Czech](https://www.mesec.cz/clanky/falesny-sef-vas-pozada-o-platbu-firmy-tak-prichazeji-i-o-desitky-milionu/)
- Google Workspace: [2-Step Verification for a company](https://knowledge.workspace.google.com/admin/security/deploy-2-step-verification?hl=en-GB), [app access to company data](https://support.google.com/a/answer/13152743)
- Law (in Czech): [reporting a personal data leak](https://portal.gov.cz/sluzby-vs/S30277), [rules for labelling AI](https://mpo.gov.cz/cz/rozcestnik/pro-media/tiskove-zpravy/pravidla-pro-oznacovani-obsahu-vygenerovaneho-nebo-upraveneho-umelou-inteligenci-se-blizi--293857/)
