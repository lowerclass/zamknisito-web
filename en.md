# Lock it down

Five steps, under twenty minutes. They close most of the doors scammers use to get to ordinary people. Go through the rest chapter by chapter, whenever you have time.

These guides are for iPhones running iOS 27.

**Why I made this:** After a series of AI-powered attacks, I was advising my friends on what to do. The advice kept piling up, so I turned it into this page.

## Start here: 17 minutes

1. **Update your iPhone (1 minute).** Settings → General → Software Update. If something is waiting there, install it now, tonight at the latest. The latest version is [27.3.1 from 21 December 2026](https://support.apple.com/en-us/100100).
2. **Turn on Stolen Device Protection (3 minutes).** A thief who knows your passcode can then no longer change your Apple Account password with the passcode alone.
3. **Add a second authentication step to Google (5 minutes).** An email password is not enough by itself. Whoever has your email can use it to reset your other passwords.
4. **Lower your bank limits and turn on alerts (6 minutes).** If something goes wrong, you lose less and you hear about it straight away.
5. **Save your bank's phone number (2 minutes).** Copy it from the back of your card. When someone calls “from the bank”, you hang up and call this number.

One sentence that always holds: **when someone rushes you and wants money, a code or access, hang up and check another way.**

# 1. Security

Set it up once and it works for you from then on.

## Google Account

Your email is the master key. Passwords for shops, social networks and other services are reset through it, so lock it first.

Always type myaccount.google.com into the browser yourself. Never follow a link from an email.

### Turn on 2-Step Verification (5 minutes)

**Why:** an attacker who knows your password still cannot get in without the second authentication step. Authentication means proving it is really you.

1. Open myaccount.google.com and sign in.
2. Tap **Security & sign-in**.
3. Find **How you sign in to Google** and turn on 2-Step Verification.
4. Choose a prompt on your phone or an authenticator app as the second authentication step. Keep text-message codes as a backup, because they are [more exposed to attacks on your phone number](https://support.google.com/accounts/answer/185839).
5. Get your backup codes, print them and keep them with your documents. Do not leave them in your email or notes.

**How you know it works:** sign in from a private window. After the password, Google asks for a second confirmation.

### Create a passkey (2 minutes)

**Why:** you sign in with your face or fingerprint instead of a password. A passkey will not work on a fake page, so a scammer cannot talk you out of it.

1. Have iCloud Keychain turned on. If it is off, the iPhone will prompt you.
2. In the browser, open myaccount.google.com/signinoptions/passkeys.
3. Tap **Create a passkey** and confirm once more.
4. Confirm with your face or fingerprint.

**Careful:** create a passkey only on a device you own. [Anyone who can unlock that device can get into your account](https://support.google.com/accounts/answer/13548313).

**How you know it works:** sign out and sign in again. Google offers Face ID instead of the password.

### Check how you would recover the account (2 minutes)

**Why:** an old phone number on the account can lock you out. Someone else's number would help someone else.

1. Open **Security & sign-in**.
2. Check the recovery phone and recovery email.
3. Remove everything you no longer use or do not recognise.

**How you know it works:** you see only your current number and an email address you can open.

### Remove strange devices and forgotten apps (6 minutes)

**Why:** an app you once tapped “Allow” for may still have access today.

1. Under **Your devices**, tap **Manage all devices**. Sign out of anything you do not recognise or have sold.
2. Open myaccount.google.com/linkedapps. Remove apps you do not use.
3. In Gmail on a computer, open the settings and check **forwarding** and **filters**. Attackers use them to send themselves copies of your mail.

**How you know it works:** you can say what every device and app on the list is.

**For people at higher risk:** journalists, politicians and anyone being targeted should look at Google's [Advanced Protection Program](https://landing.google.com/advancedprotection/). It is stricter and less convenient.

## Passwords and password managers

One password for everything is like one key for your flat, car and office. When it leaks from one shop, scammers try it everywhere else automatically.

The answer is a password manager. It is an app that remembers passwords for you. It makes up a different one for each account and fills it in.

### Which manager to choose

- **Apple Passwords:** my pick for anyone with an iPhone. The app is already on the phone, it is free and there is nothing to install. It is less comfortable on a Windows computer.
- **Bitwarden:** if you switch between iPhone, Windows or Android. The free plan stores [unlimited passwords on all your devices](https://appmaxx.com/en/2026/09/25/best-password-managers/), and independent experts audit its code.
- **Proton Pass:** similar to Bitwarden. It can also hide your real email, with ten free aliases.
- **1Password:** comfortable for families, but paid only.
- **Google Password Manager:** enough if you use Chrome everywhere. Your passwords are then tied to your Google Account, so lock that first.

**Starting matters more than the brand.** Pick one and use only that one. Nobody can keep track of passwords scattered in three places.

### Turn on the Passwords app on your iPhone (2 minutes)

**Why:** the phone then suggests a strong password and next time fills it in with your face or fingerprint.

1. Settings → General → **AutoFill & Passwords**. Turn on AutoFill.
2. Settings → your name → iCloud → **Passwords & Keychain**. Turn on syncing so you do not lose your passwords with the phone.
3. Settings → Apps → Passwords. Turn on **Detect Compromised Passwords**.
4. Next time you sign up somewhere, take the strong password the iPhone suggests. Do not make up your own.

**How you know it works:** on a sign-in page your name appears above the keyboard, and the password fills in after Face ID.

**Careful:** your passcode protects these passwords. Turn on Stolen Device Protection too.

### Replace reused and leaked passwords (15 minutes for the first five)

**Why:** you do not have to change everything at once. Start with the accounts that would hurt most.

1. Open the Passwords app → **Security**. You will see leaked, reused and weak passwords.
2. Start with your email. Then your Apple Account, social networks and shops that have your card saved.
3. Sign in to each account, change the password and let the manager make it up.
4. Change the rest gradually, whenever you sign in somewhere.

**How you know it works:** there are fewer warnings under Security, and your email is not among them.

**When to change a password:** when it has leaked, when you use it elsewhere or when someone else knows it. You do not need to change it regularly.

### Start with Bitwarden (10 minutes)

**Who it is for:** anyone who does not use only Apple devices. If the Passwords app is enough for you, skip this guide.

1. Install Bitwarden from the App Store and create an account.
2. Make up a master password from four or five random words, such as “anchor-bagel-fog-tram”. Do not use this example.
3. Write it on paper and keep it with your documents. If you forget it, Bitwarden cannot restore it.
4. Turn on two-step login in the account settings.
5. On the iPhone, open Settings → General → AutoFill & Passwords and turn on Bitwarden.

**How you know it works:** you save a password on the phone and see it on your computer too.

### Passwords you make up yourself

**Why:** you need to know your phone passcode, the manager's master password and your email password by heart.

- **Length beats complexity.** The Czech cyber security agency considers a password strong [from 12 characters](https://osveta.nukib.gov.cz/mod/page/view.php?id=1856). Four random words are longer and easier to remember.
- **No personal details.** A child's name, a dog's name and a birth year can be found on social media.
- **No “Password1”, “Password2”.** Whoever knows one will guess the next.
- **Paper at home is fine.** A note on the monitor, an email to yourself or a note in your phone is not.

### What if the password manager gets hacked?

**The risk exists, but it is smaller than one password for everything.** A good manager encrypts your passwords so that not even its maker can open them without your master password.

- **The manager also helps against scammers.** It will not offer your password on a fake page. If nothing fills in, check the address and do not type the password yourself.
- **Keep your email backup codes on paper.** If you lose the manager, you can at least get into your email.
- **Never send a password in a message.** Share it with your family inside the manager.

## Your bank

A well-set account limits the damage even if someone fools you. Every bank names its menus a little differently. If you cannot find something, call the helpline and say what you want to set.

### Set limits that match your real needs (4 minutes)

**Why:** the limit is the ceiling on your loss. You do not need a huge limit to buy groceries.

1. In your banking app, find the limits for card payments, online payments, cash withdrawals and transfers.
2. Set them to fit an ordinary month. Online payments can be quite low.
3. Raise the limit before a big purchase, then put it back.

**How you know it works:** you can say how much could leave the account in a single day, and that amount would not ruin you.

### Turn on alerts for every payment (2 minutes)

**Why:** you find out about a stranger's payment in moments, not at the end of the month.

1. In the banking app, turn on notifications for card payments and outgoing transfers.
2. Make sure the iPhone has not muted them.

**How you know it works:** pay for a coffee and wait for the phone to buzz.

### Pay online with a virtual card

**Why:** a virtual card has a different number from the one in your wallet. If a shop leaks it, you cancel only that one.

1. Look for “virtual card” in your banking app. Not every bank offers one.
2. Give it its own low limit.
3. In a shop you do not know, use a single-use card if your bank has one. Once you have paid, [nobody can use it again](https://www.penize.cz/tema/virtualni-karta).

**How you know it works:** online shops have only your virtual card saved.

### Keep savings separate (3 minutes)

**Why:** someone who gets hold of your card should not reach everything at once.

1. Keep a month's money in the current account your card uses.
2. Move the rest to a savings account without a card.

**How you know it works:** no card leads to the account with your savings.

## iPhone: security

The worst case is a thief who watched you type your passcode and then took the phone. Stolen Device Protection is the main defence.

### Turn on Stolen Device Protection (3 minutes)

**Why:** the passcode alone is no longer enough for sensitive things. Saved passwords open only with your face or fingerprint. Changing the Apple Account password [takes about an hour's wait](https://support.apple.com/en-us/120340) and then a second check.

**What you need:** a passcode, Face ID or Touch ID, two-factor authentication for your Apple Account, Find My turned on and Significant Locations turned on.

1. Turn on Significant Locations & Routes and leave it on: Settings → Privacy & Security → Location Services → System Services → **Significant Locations & Routes**.
2. Open Settings → **Face ID & Passcode** and enter your passcode.
3. Tap **Stolen Device Protection** and turn it on. If it is already on, go to the next step.
4. Under **Require Security Delay**, choose **Always**. The protection then works at home and at work too.

**How you know it works:** the switch is on and the delay says “Always”.

**Before you sell the phone:** turn the protection off first, and do it at home. Allow for the hour's wait.

### Lock your Apple Account (3 minutes)

**Why:** your photos, backups and saved passwords are in it.

1. Settings → your name → **Sign-In & Security**.
2. Turn on two-factor authentication if it is not on yet.
3. Check the trusted phone numbers and remove old ones.
4. Add a recovery contact, such as your partner. They cannot see your data, they only help you get back in.

**How you know it works:** authentication is on and all the numbers are yours.

### Change a weak passcode (3 minutes)

**Why:** four digits are easy to read over your shoulder.

1. Settings → Face ID & Passcode → Change Passcode.
2. Use at least six digits. Better still, use a longer code of letters, digits and symbols such as ! or #. Turn that on under Passcode Options → Custom Alphanumeric Code. Do not use a date of birth.
3. In public, unlock with your face. If you have to type the code, cover it with your hand.

**How you know it works:** nobody knows the code unless you would also give them your house keys.

### Let the phone update itself (1 minute)

**Why:** updates fix holes attackers already know about. If you forget, the phone catches up for you.

1. Settings → General → Software Update → Automatic Updates.
2. Turn on “Automatically Install” for iPhone updates and for system files.

**How you know it works:** the same screen says the system is up to date.

**Do not rely on this alone:** an automatic update can arrive [one to four weeks after release](https://macrumors.com/2022/03/30/apple-explains-why-ios-auto-updates-later). Look there once a week and install the new version yourself.

### What the attack in late December 2026 showed

**What happened:** on 27 December someone published a way to exploit a flaw in Safari. Within 14 hours, [attackers were trying it on real websites](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit). The security firm iVerify thinks artificial intelligence probably helped them. Opening an infected page is enough. You do not download or confirm anything.

**Who it affects:** iPhones running iOS 27.0 to 27.2.1. Apple had already fixed the flaw on 14 December in version 27.3. You will find your version in Settings → General → About.

**What to take from it:** the fix was out two weeks before the attack. Anyone who updated straight away was not affected.

**Why this will happen more often:** with artificial intelligence, [less skilled people can mount such an attack, and faster](https://www.independent.co.uk/tech/iphone-update-security-hacker-ai-cyber-attacks-b3110930.html). You have days to update, not weeks.

**Avoiding suspicious sites is not enough:** in a similar recent attack, hackers reached very popular sites through a service those sites use.

**If you were browsing on an older version after 28 December:**

1. Update your iPhone first.
2. Sign out of your email, social networks and other important accounts on all devices. Then sign in again.

**Why a new password is not enough:** the attack goes after a browser that is already signed in. A new password or a second authentication step does not stop a stolen sign-in. Signing out does.

**No need to panic:** the attack is still unreliable, and as of 31 December iVerify had not seen it steal anyone's data.

### Turn on scam detection (2 minutes)

**Why:** this is new in iOS 27. An app can ask the phone whether someone may be talking you into a fraudulent payment. You have to turn it on yourself.

1. Settings → Privacy & Security → **Impersonation Risk Detection**.
2. Turn on **Share with App Developers**.

**What is shared:** the app gets [only a risk level](https://support.apple.com/en-us/127906). Apple does not analyse the content of messages, photos or emails. The phone does send Apple the resulting assessment, and Apple [combines it with your account activity](https://www.apple.com/legal/privacy/data/en/trust-insights/). Apple also learns what you were doing in the app, such as making a payment. If you want Apple to know as little as possible, leave this off.

**Do not rely on it:** it works only in apps that support it.

**How you know it works:** the same screen lists the apps that asked recently. The change can take a day to apply.

**Careful:** if someone tells you to turn this off, they are probably a scammer.

### Lock your banking app with your face (1 minute)

**Why:** you can lend someone an unlocked phone and they still cannot get into your bank.

1. Touch and hold the app's icon.
2. Choose **Require Face ID** and confirm. Lock mail, photos or messages the same way.

**How you know it works:** the app asks for your face when it opens.

### Only for a few: Lockdown Mode

Apple describes it as [extreme protection](https://support.apple.com/en-us/105120) for the very few people who might face a highly sophisticated attack. It blocks most attachments in Messages and some websites stop working. Most people do not need it.

You will find it in Settings → Privacy & Security → Lockdown Mode.

## Antivirus

You do not need one on an iPhone. On a computer you do, but you probably already have it, for free.

### On a computer

**Why:** both Windows and Mac come with their own antivirus. You only need to check that it is running.

1. Windows: open Windows Security → Virus & threat protection and check that protection is on.
2. Mac: the [XProtect](https://support.apple.com/en-in/guide/security/sec469d47bd8/web) antivirus runs by itself. Just keep automatic updates turned on.
3. Do not install two antivirus programs at once. [They can get in each other's way](https://www.ncsc.gov.uk/guidance/what-is-an-antivirus-product).

**Do not rely on this alone:** an antivirus will not help if you give a scammer your password or code yourself.

### On an iPhone

**Why you do not need it:** each app can reach only its own data. An antivirus from the App Store therefore [cannot properly scan the phone](https://ncsc.gov.uk/collection/device-security-guidance/policies-and-settings/antivirus-and-other-security-software).

**What helps more:** regular updates and installing apps only from the App Store.

**If a window says “we found viruses”:** it is almost always a scam. The steps are under Fake messages and QR codes.

## iPhone: privacy

Security protects you from a thief. Privacy keeps companies from knowing more about you than they need. The basics take about a quarter of an hour, the advanced part at the end another ten.

### Stop apps from tracking you (1 minute)

**Why:** apps connect what you do elsewhere and use it to show you ads.

1. Settings → Privacy & Security → **Tracking**.
2. Turn off **Allow Apps to Request to Track**.

**How you know it works:** apps [stop asking](https://support.apple.com/en-us/102420) and have to treat it as a no.

### Go through your location settings (5 minutes)

**Why:** a torch or a game does not need to know where you live.

1. Settings → Privacy & Security → **Location Services**.
2. Go through the apps one by one. If an app does not need your location, choose **Never**.
3. For maps and transport, choose **While Using the App**.
4. For weather and similar apps, turn off **Precise Location**. An approximate place is enough.

**Leave Significant Locations & Routes on.** Stolen Device Protection needs it. The data is encrypted and [Apple cannot read it](https://www.apple.com/legal/privacy/data/en/location-services/).

**How you know it works:** only a few apps are left on “Always”, and you know why for each one.

### Hide messages on the lock screen (1 minute)

**Why:** otherwise anyone who can see the phone on the table can read a code from your bank.

1. Settings → Notifications → Show Previews.
2. Choose **When Unlocked**.

**How you know it works:** on a locked phone you can see that a message came, but not what it says.

### Check microphone, camera and photos (3 minutes)

**Why:** a permission you gave three years ago is still valid.

1. Settings → Privacy & Security, then Microphone, Camera and Photos in turn.
2. Turn off the apps that do not need it.
3. For photos, allow only selected pictures instead of the whole library.

**How you know it works:** every list contains only apps that make sense to you.

### Limit what Apple knows about you (4 minutes)

**Why:** Apple collects less than others, but it does collect. Most of these options give you nothing useful.

1. Settings → Privacy & Security → Apple Advertising. Turn off “Personalized Ads”.
2. Go back one step, open “Analytics & Improvements” and turn off “Share iPhone Analytics”.
3. In the same place, turn off “Improve Siri & Dictation”. Otherwise Apple [may store recordings of what you say](https://www.apple.com/legal/privacy/data/en/improve-siri-dictation/). The option may also be called “Improve Siri & Apple Intelligence”.
4. Settings → Siri → Siri & Dictation History. Delete the history.
5. Settings → your name → Media & Purchases → View Account. Turn off “Personalized Recommendations”.
6. Settings → Privacy & Security → Location Services → System Services. Turn off “Routing & Traffic”, “Improve Location Accuracy” and “Suggestions & Search”. **Leave Significant Locations & Routes on.**

**What to expect:** you will not see fewer ads. They just will not be picked for you. The switches may not stop everything either. Researchers reported in 2022 that the App Store sent Apple data [even with analytics turned off](https://www.heise.de/en/news/iPhone-Analytics-US-privacy-lawsuit-against-Apple-partially-fails-11152249.html).

### Hide that you read emails (1 minute)

**Why:** marketing emails often contain an invisible image. It tells the sender when you opened the message.

1. Settings → Apps → Mail → Privacy Protection.
2. Turn on “Protect Mail Activity”.

**Careful:** this works only in Apple's Mail app, not in Gmail or others.

### Send photos without the location (when sharing)

**Why:** a photo from home can contain the exact place it was taken.

1. In Photos, select a picture and tap share.
2. At the top, open “Options” and turn off “Location”.

### Advanced: Advanced Data Protection (10 minutes)

**Why:** after that, not even Apple can open most of your iCloud data.

1. First set up a recovery contact or a recovery key.
2. Update all your Apple devices.
3. Settings → your name → iCloud → **Advanced Data Protection** → Turn On Advanced Data Protection.

**The price:** if you lose every recovery method, [not even Apple can give you your data back](https://support.apple.com/en-us/108756). If you cannot store the key safely, leave this off.

## Browsers

If you do not want to fiddle with anything, stay with Safari and turn on one new option. If you want fewer ads and less tracking, install Brave.

### Which one to choose

- **Brave:** for most people who dislike ads. It blocks trackers as soon as you install it.
- **Safari:** for anyone who does not want to install anything. It is already on the iPhone with basic protection turned on.
- **DuckDuckGo:** a simple browser with its own search engine. There is almost nothing to set.
- **Firefox:** for anyone who also uses it on a computer and likes to tune the protection.
- **Chrome:** convenient if you live in Google. I would not choose it for privacy.

**What a test on the iPhone showed:** in November 2026, Brave stopped [all 19 trackers and DuckDuckGo 17](https://privacytests.org/ios). Firefox, Safari and Chrome reliably stopped none with default settings. The Safari tested was still the iOS 26 version.

### Set up Safari (2 minutes)

1. Settings → Apps → Safari.
2. Check that Prevent Cross-Site Tracking is on.
3. Open **Advanced** at the bottom. Check that Advanced Tracking and Fingerprinting Protection is set to All Browsing. That has been the default since iOS 26.
4. In the same place, turn on **Global Privacy Control**. It [arrived in iOS 27.3](https://9to5mac.com/2026/12/17/ios-27-3-has-hidden-new-privacy-feature-heres-how-to-enable-it/) and tells websites you do not want your data sold. Not every site respects it.

**How you know it works:** open a news site and view Safari's privacy report. It shows which trackers were stopped.

### Switch to Brave (3 minutes)

1. Install Brave from the App Store. Check that the developer is Brave Software.
2. Settings → Apps → Default Apps → Browser App, then choose Brave.
3. Leave Shields on, the lion icon next to the address. If a site breaks, turn them off for that site only.

**How you know it works:** a link from a message opens in Brave, and the lion icon shows how many items were blocked.

### What a browser cannot do

- **A private window** does not hide you from the website, your employer or your operator. It only leaves no history on the phone.
- **No browser** is sure to spot a scam page. Always open your bank from its app, never from a link.

## Home router

The router is the box all your internet at home goes through. In April 2026 authorities warned that a Russian group had taken over TP-Link routers around the world. Those most at risk [still had the factory password](https://nukib.gov.cz/cs/infoservis/aktuality/2394-routery-tp-link-kompromitovany-ruskym-statnim-akterem-apt28/).

**Geek level:** here you change network settings, and a mistake can cut you off from the internet. If you are not sure, do the first two guides and ask someone experienced for help with the rest.

### Get into the settings

1. Connect your iPhone to your home wi-fi. Open Settings → Wi-Fi and tap the “i” next to your network.
2. Find Router and write down the number next to it. It often starts with 192.168.
3. Enter it in your browser as an address. Some routers use the maker's app instead.
4. Sign in. The name and password are usually on a label on the router. If they are not, call your internet provider.

**Before you change anything:** look for “Backup” and download a copy of the settings. It may contain passwords, so do not send it to anyone.

**How you know it works:** you can see your router's settings and you know how to get back to them.

### Change the admin password and update

**Why:** a router has two passwords. One connects you to the wi-fi, the other changes the settings. Whoever has the second one [can change the first one too](https://consumer.ftc.gov/articles/how-secure-your-home-wi-fi-network).

1. Find the administrator password. Set a new one that is long and different from your wi-fi password.
2. Save it in your password manager.
3. Find Firmware Update. Install the update and turn on automatic updates if the router has them.
4. Ask your provider: “Does my router still get security updates? If not, will you replace it?”

**How you know it works:** the old administrator password no longer lets you in.

### Fix “Weak Security”

**Why:** this message on an iPhone does not mean your password is short. The router uses outdated encryption, and a longer password will not fix it.

1. In the wi-fi settings find Security.
2. Choose **WPA3 Personal**. It is [the most secure](https://support.apple.com/en-us/102766).
3. If an older device then cannot connect, choose WPA2/WPA3 Transitional.
4. If the router does not have that either, choose WPA2 Personal (AES). Avoid anything called WEP or TKIP.

**How you know it works:** the iPhone no longer reports weak security for your network.

### See who is on your wi-fi

1. Open the list of connected devices.
2. Is there one you do not recognise? Rule out your own first. Turn off wi-fi on your phone, wait two minutes and check the list from another device. If the entry is gone, it was your phone.
3. If the device really is a stranger's, change the wi-fi password. Then reconnect everything you own.
4. If the router can do it, turn on alerts for new devices.

**How you know it works:** you know whose every device on the list is.

### Give guests and smart devices their own network

**Why:** neither a visitor nor a smart bulb needs to see your computer. [A separate network](https://cyber.gc.ca/en/guidance/routers-cyber-security-best-practices-itsap80019) lets them reach only the internet.

1. Turn on the guest network and give it its own password.
2. Keep guest access to your local network turned off.
3. Move cameras, plugs and the TV one at a time and check each one still works. Sending video from your phone to a TV on a separate network may not work.
4. If you turn the guest network off with a timer, do not keep cameras on it. They would disconnect too.

**How you know it works:** a phone on the guest network cannot find your printer.

### Turn off what you do not use

Change only one thing at a time, then check that the internet still works.

1. **Remote management**, sometimes called Web Access from WAN. Turn it off so nobody can change the settings from the internet. You can still get in from home.
2. **WPS**, connecting with a button or a short number. That number [can be guessed by trying](https://cyber.gc.ca/en/guidance/routers-cyber-security-best-practices-itsap80019).
3. **UPnP**. Devices use it to open a way from the internet into your home by themselves, and [malware can abuse that too](https://cyber.gc.ca/en/guidance/universal-plug-play-itsap00008). After turning it off, try your online games.
4. **Port forwarding**. Delete only rules whose purpose you know, for example for a camera you no longer have.

**A restart is not a reset:** a restart means turning the router off and on. The Reset button restores factory settings and erases everything.

**How you know it works:** the internet, TV and games run as before and remote management is off.

## Backups and 72 hours

The other guides protect you from an attack. These are for the moment something stops working: your phone, bank, internet or electricity.

The official Czech guide to the first three days is at [72h.gov.cz](https://www.72h.gov.cz/en).

### A check once a year

**Why:** over time your settings drift away from how you live. Put one day in your calendar, for example in early January.

1. **Passwords:** replace leaked, reused and short ones. The steps are under Passwords and password managers.
2. **Second authentication step:** check that your email, Apple Account, bank, WhatsApp and social networks all have it.
3. **Bank:** go through limits and notifications. Get a virtual card for online shopping.
4. **Backups:** make a new one and try opening something from it.
5. **Home:** count your cash and check your supplies.

**How you know it works:** your calendar has a repeating reminder for next year.

### Keep a backup off the internet too

**Why:** if you lose both your phone and your account, you still have a copy nobody can reach over the internet.

1. Connect the iPhone to a computer with a cable. On a Mac open [Finder and select the phone](https://support.apple.com/en-us/108796), on Windows use the Apple Devices app.
2. Turn on backup encryption and click Back Up Now. Save the password in your password manager, because you cannot restore the backup without it.
3. Copy photos and important documents to an external drive. If iCloud Photos is on, the phone backup does not contain them and you have to download them separately.
4. Unplug the drive and keep it somewhere other than the computer.

**How you know it works:** you plug the drive back in and open one photo and one document from it.

### Have cash and a second way to pay

**Why:** in an outage, cards, cash machines and the banking app may not work.

1. Keep enough cash at home for several days of everyday shopping, ideally a week. Have coins and different notes.
2. Store it in a safe place, not with your payment card.
3. Consider a second account with a different bank. The [Czech cyber security agency](https://echo24.cz/a/HJJzs/zpravy-domov-hotovost-vice-bank-i-karet-nukib-radi-jak-ochranit-sve-penize-v-dobe-kybernetickych-utoku) recommends it too.

**Do not overdo it:** leave your savings in the bank. The Czech finance ministry and central bank [advise against withdrawing them as a precaution](https://www.echo24.cz/a/HJ77P/zpravy-ekonomika-nepodlehejte-panice-vase-uspory-jsou-v-bankach-v-bezpeci-rika-mf-kyberutoky).

### Prepare your home for 72 hours

**Why:** in a major outage or a flood, the first three days tend to be the hardest.

1. Open the official Czech guide [72 hours at 72h.gov.cz](https://www.72h.gov.cz/en).
2. Go through the [list of emergency supplies](https://www.72h.gov.cz/en/emergency-supplies) and add what you are missing. The main items are water, food, medicines, a battery radio and torch, and cash.
3. Write important phone numbers on paper. A dead phone will not show them to you.

**How you know it works:** everyone at home knows where the supplies and the paper with numbers are.

## True or myth

Videos about “hidden iPhone settings” mix good advice with nonsense. Here are six you will run into.

### “Dial *#21# to find out if someone is listening in”

**Myth.** The code only shows [whether your calls are being forwarded](https://checkyourfact.com/2020/07/29/fact-check-dialing-code-reveal-iphone-tapped). It cannot detect a tap or a hacked phone.

**Beware the reverse trick:** never dial a code that starts with *21* or **21* and continues with a stranger's number. You would forward your own calls to a scammer.

### “Turn off Significant Locations & Routes, Apple is tracking you”

**Leave it on.** [Otherwise sensible sites](https://www.idropnews.com/how-to/iphone-privacy-settings-turn-off-2026/267021/) tell you to turn it off. But without Significant Locations, [Stolen Device Protection does not work](https://support.apple.com/en-us/120340). Apple cannot read these places either, because they are encrypted.

### “Stop apps from asking to track you”

**True.** It takes a minute and you lose nothing. The steps are under iPhone: privacy.

### “Never charge at the airport, they will steal your data”

**Mostly exaggerated.** In 2025, researchers showed in a lab that a rigged charger can get past even the question whether you trust it. Still, [there are no documented attacks on ordinary people](https://en.wikipedia.org/wiki/Juice_jacking). The simplest answer is to charge from a wall socket with your own adapter.

### “With a VPN you are safe”

**Only partly.** A VPN hides your connection from whoever runs the wi-fi. It does not protect you from a fake banker or a fraudulent shop. A free VPN may also make its money from your data.

### “2-Step Verification is enough, stop there”

**Not quite.** Someone can talk a text or app code out of you over the phone. A passkey cannot be talked out of you, so it is better. But even a passkey does not help if someone uses an outdated phone to steal a sign-in that is already complete.

# 2. Scams

Here the decision is yours. It is enough to know a few tricks that keep repeating.

## Fake phone calls

A scammer usually does not need to break into the bank. Convincing you is enough. In the Czech Republic alone, banks recorded [90,936 attacks on clients and losses of CZK 2.13 billion](https://www.mesec.cz/aktuality/kybersmejdi-v-cesku-spachaji-v-prumeru-58-trestnych-cinu-denne/) in 2025.

### The fake banker and the fake police officer

**What it looks like:** a “banker” calls to say someone is taking out a loan in your name or emptying your account. Soon a “police officer” calls and confirms it. The number on the display looks right, because [it can be faked](https://www.ceskenoviny.cz/tiskove/zpravy/falesny-banker-proc-muze-podvodny-hovor-pusobit-tak-duveryhodne/2872647). They want you to move your money to a “safe account” and tell nobody.

**What you do:**

1. Hang up. You do not have to apologise or explain.
2. Dial your bank yourself, using the number on your card. If a “police officer” called, dial the official police number.
3. Do not call back the number that called you.

**Rules with no exceptions:**

- There is no such thing as a safe account. Neither a bank nor the police will [ever ask you to move your money yourself](https://www.kb.cz/cs/o-bance/novinky/bezpecnost/falesne-telefonaty-a-utoky-podvodniku-cili-nejen-na-firmy-a-podnikatele).
- You never tell anyone your PIN, password or a code from a text or an app.
- You do not install an app because someone on the phone told you to. They could use it to control your device.
- You do not hold your card to your phone because someone told you to. It is [a newer trick for misusing cards](https://www.kb.cz/cs/o-bance/novinky/bezpecnost/podvodna-volani-a-vylakani-karetnich-udaju-vc-pinu).
- Before every confirmation you read the amount and the recipient. You confirm only what you entered yourself.

**Tell your family:** call your parents and go through this together. Agree on a word only the family knows, in case someone calls in “your” voice.

## Fake messages and QR codes

Scam messages are no longer full of mistakes. What gives them away is that they rush you and want you to tap something.

One rule covers most of them: **do not tap the link in a message, open the app or website yourself.**

### How to spot a scam message

- **It rushes or scares you.** “Your parcel will be returned”, “we will block your account within 24 hours”.
- **It wants a card, password or code.** A carrier, an authority or a bank does not ask for these in a message.
- **The address does not match.** What counts is the part just before the first slash. For example, dpd.com.parcel-info.com does not belong to DPD but to parcel-info.com.
- **It is from a friend, but it sounds odd.** Someone may have stolen their account. Call them.

**What to do with it:** fill in nothing, report it as spam and delete it. If you have already entered something, open “I've been scammed, what now?”.

### The fake courier

**What it looks like:** a message arrives from “the post office” or “DPD”. A small fee is missing or your address needs confirming. The link leads to a copy of their website, which asks for your card number.

1. Stop and ask yourself whether you are expecting a parcel at all.
2. Open the app of the carrier or the shop you bought from. Enter the tracking number there.
3. If there is no fee there, it was a scam.

**How you know it is fine:** you find the same information in an app you opened yourself.

### The marketplace buyer

**What it looks like:** you are selling a pram. A buyer says they will send a courier and you should “receive” the money through a link. The page looks like the post office or the marketplace and asks for your card details.

1. Stay in the marketplace chat. If the buyer pulls you to WhatsApp, be alert.
2. Give them only your bank account number. You need nothing else to receive money.
3. Send the goods once you see the money in your account. A screenshot from the buyer is not proof.

**A rule with no exceptions:** a card number is for paying, not for receiving money. Czech police say [such links are fake](https://www.obechradcany.cz/aktuality/varovani-policie-cr).

### The fake virus warning

**What it looks like:** you are browsing and a window pops up: “We found 9 viruses on your iPhone”. It wants you to install something, pay or call support.

1. Do not tap anything in the window and do not call the number.
2. Close the tab. If that does not work, close the whole browser.
3. If you have already installed something or entered details, open “I've been scammed, what now?”.

**A rule with no exceptions:** a web page cannot tell whether your phone has a virus. Apple says such windows are [usually fraudulent ads](https://support.apple.com/en-us/102568).

### QR codes

**Why:** a QR code is just a link you cannot read. Scammers stick their own codes over the ones on parking machines and send them in emails.

1. Check whether the code is a sticker over the original print. If it is, do not scan it.
2. Point the camera and first read the address that appears. Only then tap it.
3. Pay for parking in an app or at the machine instead.
4. When you pay by QR code, check the recipient and the amount in your banking app.

**How you know it is fine:** the address belongs to the city, business or company you want to pay.

## WhatsApp

From a stolen account, the scammer writes to your friends, and they believe it because the message came from you.

### Lock WhatsApp (3 minutes)

**Why:** whoever talks the six-digit code out of you signs in as you and starts borrowing money from your friends. Your own PIN stops them.

1. Open WhatsApp → Settings → Account → **Two-step verification** and turn it on.
2. Make up a six-digit PIN. Do not use your phone passcode or a date of birth.
3. Add an email you can use to reset the PIN.
4. Save the PIN in your password manager.

**How you know it works:** the same screen says verification is on.

**A rule with no exceptions:** you never send the six-digit WhatsApp code to anyone. Not even to a friend who “sent it to your number by mistake”.

### Check who else reads your WhatsApp (2 minutes)

**Why:** a scammer does not have to steal the account. They can link one more device and read along. A [link to a vote or a contest](https://chybelomalo.cz/podvody/prevzeti-whatsapp-uctu/) often leads you into it.

1. Open WhatsApp → Settings → **Linked devices**.
2. Tap every device you do not recognise and log it out.
3. If you are not sure, log out all of them. You can link your computer again in a moment.

**How you know it works:** the list shows only your computer, or nothing.

**Careful:** never confirm a link you did not start yourself. No vote needs it.

## I've been scammed, what now?

Do not be ashamed, and call right away. With money, minutes matter. It can happen to anyone.

### I sent money or told someone a code

1. **Call your bank** on the number on your card. Say: “I have been scammed. Stop the payment and block access to my account.”
2. **Block the card** in the app, if you can still get in.
3. **Report it to the police** in your country.
4. **Delete nothing.** Save numbers, messages and screenshots. The police will want to know how it happened.
5. **Do not trust anyone who promises to recover the money** for a fee. It is often another scam.

### I entered my details on a fake page

1. **Card:** block it in your banking app and call the number on the card.
2. **Online banking login:** call your bank right away and have access blocked.
3. **Password:** change it where it belongs and everywhere else you use it.
4. **Do not confirm anything in your banking app** that you did not enter yourself.
5. Save the message and the page address and report it to the police.

### I got an email saying my data leaked

The message may be real or fake. The steps are the same either way, and they start with not tapping anything.

1. **Check it elsewhere.** Open the company's website or app yourself and look for news of the leak there.
2. **Find out exactly what leaked.** If it was only your email, mainly expect more scam messages. If it was a password, go to the next step. If it was your card or access to your bank, call the bank right away.
3. **Change the password** at that company and everywhere you use the same or a similar one. Do it even if the company says the passwords were encrypted. A weak password can be guessed.
4. **Turn on two-step verification** and sign out all other devices.
5. **Check the account.** Go through payments, recent sign-ins and changed settings. If a card was involved, freeze it for now in your banking app and set the limit for online payments to zero.
6. **Stay alert even six months later.** A scammer who knows your name and where you shop sounds convincing on the phone.

**Where to find older leaks:** enter your email at haveibeenpwned.com. It shows which known leaks it has appeared in. Do not enter a password there.

### I installed an app someone told me to

1. Turn off wi-fi and mobile data on that device.
2. From another phone, call your bank and have access blocked.
3. From another device, change your email password.
4. Do not use the device for banking until someone experienced has checked it.

### Someone is in my Google Account

1. If you cannot sign in, open accounts.google.com/signin/recovery.
2. Change the password and turn on 2-Step Verification.
3. Sign out strange devices under **Your devices**.
4. Check forwarding and filters in Gmail, the recovery phone and email, and connected apps.
5. Change the password everywhere you used the same one.

### My WhatsApp was stolen

1. Open WhatsApp and sign in again with your number. The code goes to your SIM, and [the other devices are logged out](https://thecondia.com/recover-hacked-whatsapp-account/).
2. If the app asks for a PIN you did not set, the scammer set it. Try again after 7 days.
3. Under **Linked devices**, log out everything that is not yours.
4. Turn on two-step verification.
5. Call your friends or reach them another way and tell them not to send anyone money.

### My iPhone was stolen

1. From another device, open icloud.com/find and **mark the phone as lost**. You [do not need a verification code](https://support.apple.com/en-us/120837) for this. Do not put your phone number or email in the message on the screen, the thief could misuse them.
2. Call your operator and have the SIM blocked.
3. Call your bank.
4. Report the theft to the police.
5. **Do not remove the phone from Find My.** That would make it easier for the thief to [erase and sell it](https://9to5mac.com/2026/06/24/what-to-do-if-your-iphone-is-stolen-more-detailed-advice-from-apple/).
6. Do not tap messages saying “your iPhone has been found”. They often try to get your password.

## Sources

The content is current as of 1 January 2027. The minutes are estimates for someone doing this for the first time. They count taps, typing, waiting and reading the guide. They have not been measured on real people yet.

- Apple: [Stolen Device Protection](https://support.apple.com/en-us/120340), [Impersonation Risk Detection](https://support.apple.com/en-us/127906), [two-factor authentication](https://support.apple.com/en-us/102660), [Advanced Data Protection](https://support.apple.com/en-us/108756), [tracking](https://support.apple.com/en-us/102420), [location](https://support.apple.com/en-us/102647), [Lockdown Mode](https://support.apple.com/en-us/105120)
- Google: [2-Step Verification](https://support.google.com/accounts/answer/185839), [passkeys](https://support.google.com/accounts/answer/13548313), [compromised account](https://support.google.com/accounts/answer/6294825)
- Passwords: [Apple Passwords app](https://support.apple.com/en-gb/guide/personal-safety/ipsec74bc4cf/web), [Czech cyber security agency, in Czech](https://osveta.nukib.gov.cz/mod/page/view.php?id=1856), [comparison of password managers](https://appmaxx.com/en/2026/09/25/best-password-managers/)
- Links and WhatsApp (in Czech): [Czech police warning, published by the village of Hradčany](https://www.obechradcany.cz/aktuality/varovani-policie-cr), [WhatsApp account takeover](https://chybelomalo.cz/podvody/prevzeti-whatsapp-uctu/). The official WhatsApp help was not reachable during the check, so the steps come from guides by other authors.
- The December 2026 attack on iPhones: [analysis by iVerify](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit), [CBS News](https://www.cbsnews.com/news/iphone-vulnerable-hackers-update-ios-27/), [The Independent](https://www.independent.co.uk/tech/iphone-update-security-hacker-ai-cyber-attacks-b3110930.html), [Apple's list of updates](https://support.apple.com/en-us/100100)
- Antivirus: [UK National Cyber Security Centre](https://www.ncsc.gov.uk/guidance/what-is-an-antivirus-product), [Microsoft on Windows Security](https://support.microsoft.com/en-US/Windows/Security/windows-security/stay-protected-with-the-windows-security-app), [Apple on fraudulent pop-ups](https://support.apple.com/en-us/102568)
- Router: [Czech cyber security agency warning, 8 April 2026, in Czech](https://nukib.gov.cz/cs/infoservis/aktuality/2394-routery-tp-link-kompromitovany-ruskym-statnim-akterem-apt28/), [Apple on wi-fi router settings](https://support.apple.com/en-us/102766), [US Federal Trade Commission](https://consumer.ftc.gov/articles/how-secure-your-home-wi-fi-network), [Canadian Centre for Cyber Security](https://cyber.gc.ca/en/guidance/routers-cyber-security-best-practices-itsap80019). Menu names differ between makers.
- Backups and outages: [72 hours guide](https://www.72h.gov.cz/en), [backing up an iPhone to a computer](https://support.apple.com/en-us/108796), [money advice from the Czech cyber security agency, in Czech](https://echo24.cz/a/HJJzs/zpravy-domov-hotovost-vice-bank-i-karet-nukib-radi-jak-ochranit-sve-penize-v-dobe-kybernetickych-utoku)
- Data leaks (in Czech): [guide by Seznam Zprávy](https://www.seznamzpravy.cz/clanek/domaci-zivot-v-cesku-prisel-vam-e-mail-o-uniku-dat-na-nic-neklikejte-a-postupujte-podle-navodu-323922) from 29 December 2026
- Banks (in Czech): [Czech National Bank on fraud](https://www.cnb.cz/cs/dohled-financni-trh/ochrana-spotrebitele/online-podvody-chrante-sve-penize/index.html), [Czech Banking Association figures](https://www.mesec.cz/aktuality/kybersmejdi-v-cesku-spachaji-v-prumeru-58-trestnych-cinu-denne/)

## Disclaimer

This guide began as a set of personal recommendations for friends and family. It reflects the author's view as a layperson, is provided for general information only and does not replace professional advice on cyber security, law or finance.

All content is non-binding. Nobody is under any obligation to follow it. Readers decide for themselves whether and to what extent to use the recommendations, at their own discretion and at their own risk.

The texts were prepared with due care from publicly available sources. The author nevertheless does not guarantee that they are complete, accurate or up to date and, to the extent permitted by law, accepts no liability for any harm arising from their use. In case of doubt, or when dealing with a specific incident, it is advisable to contact your bank, the device manufacturer, a qualified professional or the police.
