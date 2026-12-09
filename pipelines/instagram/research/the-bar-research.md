# The Bar: research (compiled 2026-11-23)

Method: WebSearch + WebFetch on 2026-11-23. Direct fetches of help.instagram.com and transparency.meta.com returned empty pages, so Meta policy wording below comes via search-result snippets of those pages. Check the live pages before launch. "Vendor" = number reported by a company selling tools/services.

## 1. Instagram promotion guidelines
- The host is responsible for running the promotion lawfully: "the official rules, offer terms and eligibility requirements" (e.g. age and residency limits). Source: Instagram Promotion Guidelines, https://help.instagram.com/179379842258600 (accessed 2026-11-23, via search snippet; page date not shown).
- Each promotion must include "a complete release of Instagram by each entrant or participant" and an "acknowledgement that the promotion is in no way sponsored, endorsed or administered by, or associated with, Instagram." Same source.
- No inaccurate tagging: "you can't encourage people to tag themselves or others in a photo if they aren't in the photo." Same source.
- Comment-to-enter: the guidelines as quoted do not ban it. Not found: any Meta text that forbids comment entry. One guide claims a recent change bans mandatory likes/tags/shares; not confirmed in Meta text (https://kickofflabs.com/blog/instagram-giveaway-rules-2026/, accessed 2026-11-23).

## 2. Alcohol rules (Meta)
- Meta alcohol ad policy (paid ads): ads banned in some listed countries; allowed in others "subject to age restrictions". https://transparency.meta.com/policies/ad-standards/restricted-goods-services/alcohol/ (accessed 2026-11-23; page body did not load, wording from search snippet; country age table not retrieved).
- Meta Community Standards (regulated goods): certain alcohol-related content is restricted to "adults 18 years of age and older". https://transparency.meta.com/policies/community-standards/regulated-goods (via search snippet, accessed 2026-11-23).
- Instagram lets accounts set "a minimum age for your account" for all content; branded content/affiliate posts can set minimum age everywhere or per country, and it cannot be added after posting ("delete the post and create a new one"). https://creators.instagram.com/blog/instagram-creators-branded-content-share-right-audience-restrictions (accessed 2026-11-23, date not shown).
- 2019 report: businesses posting alcohol/tobacco sale content must restrict it to users 18+. https://www.tubefilter.com/2019/07/25/facebook-and-instagram-ban-user-posts-selling-alcohol-and-tobacco/ (2019-07-25; old).
- Advocacy-reported: 28% of Instagram alcohol brand accounts did not apply age protections. https://movendi.ngo/news-stories/meta-limits-reach-of-alcohol-accounts-on-facebook/ (date not checked).
- UK (CAP Code): promoters must follow both Section 8 (promotions) and Section 18 (alcohol); alcohol must not feature in promotions aimed at under-18s; alcohol marketing should not appear where 25% or more of the audience is under 18; "particular care" on social media. https://www.asa.org.uk/advice-online/alcohol-promotional-marketing.html (accessed 2026-11-23).
- Not found: a Meta rule that specifically bans or restricts contests/giveaways by alcohol-related accounts. Prize here is a subscription, not alcohol.

## 3. Engagement bait and recommendations
- Instagram (via Social Media Today, 2024-06-05): asking people "to comment with a specific word, number, or emoji" can count as gaming recommendations; "engagement bait is if the end goal is to simply maximize the quantity of engagements"; "Earnestly engaging with your audience in the comments and DMs" is not engagement bait. https://www.socialmediatoday.com/news/instagram-clarifies-advice-single-word-ctas-longer-reels/718151/
- Mosseri, Jan 2025 (reported): three key Reels signals are watch time, likes per reach, sends per reach; sends "slightly more important" for reaching non-followers. https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/ (2025, accessed 2026-11-23). Sends per reach called "one of the most important signals we use in ranking". https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/
- Mosseri (2025, Threads): more engagement-bait seen; "not all comments or replies are good." https://www.engadget.com/social-media/meta-is-working-to-fix-threads-engagement-bait-problem-173135011.html (Threads, not Instagram).
- Not found: a 2025-2026 Meta statement that a prize-for-comment specifically reduces reach.

## 4. Automated comment replies via API
- Private replies (DM to a commenter): 750 calls per hour per Instagram professional account; must be sent within 7 days of the comment; only one message until the person replies, then 24 h window. https://developers.facebook.com/docs/messenger-platform/overview/rate-limiting and https://developers.facebook.com/docs/instagram-platform/private-replies/ (accessed 2026-11-23). An older version of the rate page says "per Facebook Page".
- Public replies: POST /{ig-comment-id}/replies with `message`; requires instagram_manage_comments; limited by Business Use Case rate limits, no fixed hourly number published (check X-Business-Use-Case-Usage header). https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-comment/replies/ and https://developers.facebook.com/docs/graph-api/overview/rate-limiting/ . The "200 calls/hour" figure in blogs is not in Meta docs (not verified).
- Instagram Community Guidelines (2020 copy): don't post "repetitive comments or content"; spam section covers commercial comments with "URLs to websites". https://www.lb7.uscourts.gov/documents/19-1861URL2communityguidelines.pdf ; https://dailydot.com/instagram-url-website-links-banned-comments (older coverage).
- Links in IG comments are not clickable (older coverage, same Daily Dot source; not re-verified for 2026).
- Vendor advice only: templated repeated messages can get hidden; vary wording. https://superprofile.bio/guides/hide-spam-comments-instagram

## 5. Legal basics (prize promotions)
- US: lottery = prize + chance + consideration (illegal for private sponsors); sweepstakes removes consideration; contest replaces chance with skill. https://olshanlaw.com/sweepstakes-law-basics ; https://www.venable.com/-/media/files/events/2022/03/sweepstakes-contests-and-other-types-of-giveaways.pdf (law-firm guidance).
- Public voting that can be gamed may reintroduce chance; spell out judging criteria and tie-breaks in rules; some states treat "any degree of chance" as a lottery. Same search set (law-firm/industry summaries, e.g. https://revisionlegal.com/internet-law/online-contest-laws).
- "No purchase necessary" / free entry method needed where a purchase gives entry. https://www.viralsweep.com/blog/no-purchase-necessary (vendor).
- UK: Section 8 applies to social posts; ASA expects all significant conditions in the post itself; prize draws must be random and provable. https://www.asa.org.uk/advice-online/promotional-marketing-prize-draws-in-social-media.html
- Not found (well sourced): EU-wide rules; varies by member state.

## 6. Measured evidence on comment lift / personalization
- Tailwind (vendor, study of 60,000+ posts, dated 2020 by Shopify): contest posts get "3.5 times more likes and 64 times more comments" on average than regular posts; 91% of posts with 1,000+ comments were contests. https://tailwindapp.com/blog/instagram-contest-ideas-that-will-grow-your-followers-70-faster ; https://www.shopify.com/blog/12638405-warning-are-you-making-these-11-mistakes-with-your-giveaways-sweepstakes-and-contests . Mean, not median; no independent replication found.
- Share a Coke (names on bottles): US sales up 2.5% after 11 years of decline (WSJ via press, 2014). https://www.entrepreneur.com/article/237905 ; Effie case (brand-submitted): participating packages +11%. https://effie.org/case_studies/case/ME_2015_9935
- Spotify Wrapped 2025 (company-reported): 200M engaged users in 24 h (+19% YoY); ~500M shares on day one (+41%). https://www.musicbusinessworldwide.com/spotify-wrapped-campaign-hit-200m-engaged-users-in-24-hours-a-19-yoy-increase
- Smirnoff NZ "Instagram your fridge" (followers sent fridge photos, bartenders replied with cocktails; award entry, brand-reported): followers +676%, RTD sales +58%. https://lovethework.com/work-awards/campaigns/instagram-your-fridge-46104
- ManyChat (vendor case): 6ft6 Wine giveaway, 1,295 leads in 12 days, $0 ad spend. https://manychat.com/blog/6ft6-wines-simple-instagram-giveaway-that-secured-1295-leads-in-12-days-with-0-ad-spend/
- Not found: a brand campaign naming cocktails after followers' handles with published results.

## 7. Reel creative for comment CTAs
- Buffer (vendor, 700,000+ posts, ~68,000 accounts, published 2026-01-28): replying to comments linked to ~21% more engagement. https://buffer.com/resources/instagram-comments-engagement/
- Hootsuite self-experiment (one account, anecdotal): first-hour engagement posts outperformed; average first-hour reach 18 -> 60.6. https://blog.hootsuite.com/experiment-instagram-early-engagement/
- Pinned comments on Reels: practitioner advice only (up to 3 pins), no measured data. https://www.lilachbullock.com/how-to-pin-a-comment-on-an-instagram-reel/

## Not found / unverified
- Live text of Meta's alcohol ad page (country age table) and Instagram Promotion Guidelines: fetch returned empty; wording above is from search snippets.
- Any Meta rule that bans contests by alcohol accounts, or that bans comment-to-enter.
- Official reach penalty for reward-for-comment posts.
- Official hourly limit for public comment replies (the "200/hour" figure is unverified).
- Whether identical auto-replies with links are hidden by Instagram (vendor claims only).
- Measured data on showing the reward/example first, on-screen CTA effect, or pinned comments.
- Any "cocktail named after a follower" campaign with published outcomes.
- 2026 Mosseri statements specific to comment CTAs.
