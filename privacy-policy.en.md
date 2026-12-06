# Step Player Privacy Policy

**Effective: 2026-12-06**
**Last updated: 2026-12-06**
**Applies to version 1.0.0 and later**

Step Player ("the app", "we") helps you turn video links into a **personal study library**. You can save links, jump to a specific moment, add bookmarks and notes, organize by category, and track your progress.

We respect your privacy. This policy explains in plain language what the app handles, why, where it is stored, and how you stay in control.

If you do not agree with this policy, please stop using the app.

---

## 1. Summary

| Question | Answer |
|---|---|
| Do I need an account? | **No.** v1.0 has no accounts and no sign-in. |
| Is my study data uploaded to your servers? | **No.** The app has no backend server. |
| Can you see my notes, bookmarks or history? | **No.** They exist only on your device. |
| Are there ads? | **No.** |
| Any third-party analytics or tracking SDKs? | **No.** |
| Cross-app or cross-site tracking? | **No.** |
| Do you sell my data? | **No**, and we have no data to sell. |
| Who processes data during playback? | **Google / YouTube**, through their official embedded player, under their own policies. |

---

## 2. Information we handle

### 2.1 Stored only on your device (we cannot access it)

- Video links and video IDs you import
- Public video titles, channel names and thumbnail URLs
- Category names and colors you create
- Timestamp bookmarks and their labels
- Notes you write, and any timestamp they link to
- Playback position, total watch time, completion state
- Favorite flags and study status (inbox / in progress / completed / archived)
- App settings (theme, language)

**None of this leaves your device** unless you use "Export" and share the file yourself.

### 2.2 What we do not collect

- Name, email, phone number, mailing address
- Contacts, calendar, photos, microphone, camera, precise location
- Advertising identifier (IDFA), device fingerprints
- Your YouTube or Google account, or any login credentials
- Payment information (no in-app purchases in v1.0)
- Personal data in crash logs (no third-party crash SDK)

### 2.3 System permissions

v1.0 does not request camera, microphone, location, contacts, photos, or notification permissions. If a future version needs a new permission, we will explain why and ask first.

---

## 3. Network requests and third-party services

The app makes the following requests. **They do not contain your identity information** and are not shared with us.

### 3.1 Playback: YouTube embedded player (YouTube API Services)

The app uses **YouTube API Services**, specifically the official **IFrame Player API**, loaded in a system WebView.

- When you open the player, it communicates with Google / YouTube servers to load the video, determine playability and transmit playback data.
- YouTube may collect device information, IP address and playback behavior for its own services, advertising and abuse prevention.
- That processing is Google's responsibility and is governed by:
  - [YouTube Terms of Service](https://www.youtube.com/t/terms)
  - [Google Privacy Policy](https://policies.google.com/privacy)
- The app **does not intercept, modify or block** ads or data collection inside the player.
- We do not receive your YouTube account information and cannot access your YouTube watch history.

**By using this app you agree to be bound by the YouTube Terms of Service.**

### 3.2 Titles and channels: YouTube oEmbed

When you import a video, the app calls YouTube's public oEmbed endpoint to fetch that video's **public title and author name** for display in your library.

- The request contains only the video link, no personal information.
- Metadata is cached locally and refreshed periodically; if a refresh fails, the UI falls back to the video ID.

### 3.3 External links

When you tap "Privacy Policy", "Terms of Use", "YouTube Terms of Service", "Google Privacy Policy" or "Open in YouTube", the system opens the corresponding website. Processing on those sites is their responsibility.

### 3.4 What we do not do

- No third-party advertising SDK
- No third-party analytics, attribution or telemetry SDK
- No cookies or similar technology for cross-site tracking
- No device fingerprinting
- No cross-app tracking (therefore no App Tracking Transparency prompt)

---

## 4. Storage and security

- **Location**: a local database inside the app sandbox (`Documents`).
- **Encryption**: relies on iOS system data protection (files are encrypted while the device is locked).
- **Access**: only this app can access the data; we have no remote access path.
- **Backup**: if you enable iCloud device backup, the database may be included in your iCloud backup, managed by Apple under its policies. You can disable iCloud backup to prevent this.
- **Transport**: all network requests use HTTPS.

Because data is local only, **we cannot remotely view, restore or modify it**.

---

## 5. Retention

- Local data remains until you delete it or uninstall the app.
- Video metadata is refreshed periodically to stay consistent with YouTube.
- We keep nothing on any server, so there is no server-side retention period.

---

## 6. Your rights and controls

You have full control and do not need to contact us:

| Right | How |
|---|---|
| **Access** | Open the app |
| **Correct** | Edit bookmarks, notes, categories, status in-app |
| **Export** | Settings → Export library (JSON file you keep or share) |
| **Delete one item** | Delete the item or remove it from the library |
| **Delete everything** | Settings → Erase all data (immediate, irreversible) |
| **Delete completely** | Uninstall the app |
| **Withdraw consent** | Stop using and uninstall |

> Erasing data in this app **does not** affect your data on YouTube. To delete YouTube-side data, use the YouTube app or your Google account settings.

---

## 7. Children's privacy

The app is designed for **adult self-directed learners** and is not directed to children. We do not knowingly collect personal information from children under 13 (or the equivalent age in your jurisdiction).

If you are under the required age, please use the app only with a guardian, or do not use it.

If you believe a child's information was processed, contact us. Since we store nothing on a server, deleting the data on the device is usually sufficient.

---

## 8. International users and legal bases

We do not transmit your study data to our servers, so there is no cross-border transfer of that data by us.

Data produced by the YouTube player is processed by Google and may involve cross-border transfers under Google's policies.

If you are in the EEA, UK, Switzerland or another jurisdiction with data protection law, you may have rights of access, rectification, erasure, restriction, portability and objection. Because data is local, most of these are exercised directly in-app. Contact us if you need help.

---

## 9. California residents (CCPA/CPRA)

- We **do not sell** personal information and **do not share** it for cross-context behavioral advertising.
- We **do not collect** categories of personal information defined by the CCPA, because everything stays on your device.
- You do not need to file a request to exercise deletion: erase data in-app or uninstall.

---

## 10. Relationship with YouTube / Google

- This app is **not** an official YouTube app.
- It is not affiliated with, partnered with, or endorsed by Google LLC or YouTube.
- The app **does not download, cache or store** any video or audio, **does not offer offline playback**, **does not offer audio-only playback**, **does not modify the player**, and **does not block ads**.
- It only calls the official player's public APIs (play, pause, seek, playback rate) to support study features.
- "YouTube" is a trademark of its respective owner. The app's name, icon and description do not use it as a brand identifier.

---

## 11. Changes to this policy

If this policy changes materially (for example, a future version adds accounts, cloud sync or subscriptions), we will:

1. update the "Last updated" date on this page;
2. notify you prominently in the app;
3. obtain your consent before first use of new features where required.

Continued use of the updated app means you accept the revised policy.

---

## 12. Contact

- **Email**: `support@stepplayer.app`
- **Response time**: usually within 7 business days

We will handle requests as soon as required by applicable law.

---

## 13. Appendix: third-party components

| Component | Purpose | Collects personal data |
|---|---|---|
| YouTube IFrame Player API | Video playback | Processed by Google under its policies |
| YouTube oEmbed API | Public title and author | No (sends only the video link) |
| Drift / SQLite | Local storage | No (fully local) |
| flutter_secure_storage | Reserved (unused in v1) | No |
| share_plus | Export and share files | No (handled by the system share sheet) |
| url_launcher | Open external links | No |
| app_links | Receive `stepplayer://` deep links | No |
| shared_preferences | Remember onboarding shown | No (local) |


---

## 14. Online version

This policy is also available online:

https://jackygu2006.github.io/stepplayer-legal/privacy-policy.en.html

*This policy is provided in multiple languages. In case of any conflict or ambiguity between versions, the English version prevails.*
