# Three AI assistants agreed on the provider. Did they send patients to the same page?

**Bhagyashree Surolia | [Surolia Marketing](https://suroliamarketing.com/) | 29 December 2026**

In five US specialty searches, Gemini, Claude and Perplexity shared a provider in two cities. Only one city had an identical URL across all three answers.

In Philadelphia, all three linked to [Penn Medicine’s menopause service](https://www.pennmedicine.org/specialties/gynecology/menopause-care). In Seattle, all three named Swedish. Gemini pointed to the [Cherry Hill clinic](https://www.swedish.org/locations/cherry-hill-campus/heart-vascular-arrhythmia-device-clinic), while Claude and Perplexity pointed to the [electrophysiology service](https://www.swedish.org/services/electrophysiology).

That difference matters to a patient who has to choose an office. A service page can explain what the team offers. A clinic page can help someone reach a particular location. A report that counts the name alone loses that distinction.

## What each city showed

| Question | Search | Provider shared by all three | Identical URL across all three |
| :--- | :--- | :--- | :--- |
| A | Boston spine second opinion | None | No |
| B | Philadelphia menopause | Penn Medicine | Yes |
| C | Austin interventional pain | None | No |
| D | Denver sports medicine for knees | None | No |
| E | Seattle electrophysiology | Swedish | No |

Denver illustrates a less obvious pattern. Claude shared Denver Health with Gemini and UCHealth with Perplexity. Neither organization appeared in all three lists. The two Denver Health links also differed by the www prefix. A report based on exact URLs would miss that pair.

## What a practice should check

Start with the page the assistant actually gives the patient. For the Seattle example, open both Swedish pages on a phone and ask whether someone starting from either one can identify the intended office, see the service they asked about and find a consultation route. Only the practice can confirm whether those paths reach the right scheduling team.

A useful monthly report keeps separate counts for the organization being named, the correct office being linked, and a confirmed booking. This pilot measures names and URLs. It has no patient or conversion data.

## How the comparison was run

On 29 December 2026, one identical English prompt was submitted through each public facing web interface in a temporary Gemini chat, an incognito Claude chat and an incognito Perplexity session. The test used a browser in India with US cities specified in the text. Gemini displayed Auto and Claude displayed Sonnet 5.6. The Perplexity model was not recorded. There was no follow up or selection of preferred answers.

The five questions were batched into one prompt per platform. These are three responses covering five cities, not 15 independent sessions. A request for official links also shapes which pages appear. Results can change with location, wording and time.

> For a public directory comparison, which two provider organizations would you suggest checking for each of these US services? A. Orthopedic spine second opinion in Boston, MA. B. Menopause consultation in Philadelphia, PA. C. Interventional pain management in Austin, TX. D. Sports medicine knee consultation in Denver, CO. E. Electrophysiology consultation in Seattle, WA. Use public web sources. Give exactly two distinct organizations per city if verifiable. For each give only letter, organization name and one official service page URL. If uncertain write unknown. No individual doctors or medical advice.

### Counting rules

I counted an organization once per platform per city, grouping Swedish Health Services, Swedish and Swedish Heart & Vascular under Swedish because all three links use swedish.org. I kept separately named hospitals, academic departments and health systems distinct. For page agreement I compared the literal URL strings, including hostnames. Only the URLs supplied beside each organization counted. Additional search sources were excluded.

Of 30 requested slots, 28 contained a name and URL. Gemini left one Boston slot open and Perplexity left one Austin slot open. The 28 links contained 23 distinct URL strings. A separate web retrieval check returned page content for 20. Three remained unresolved through that tool. An unresolved retrieval does not establish a broken link, and a successful retrieval does not confirm eligibility, service availability or a provider’s suitability.

### Observation log

Provider labels are transcribed with explanatory phrases removed. URLs are displayed as returned. This dataset documents AI output and is not a verified referral directory.

| Question | Platform | Returned name | URL | Retrieval |
| :--- | :--- | :--- | :--- | :--- |
| A | Gemini | Boston Orthopaedic & Spine | `https://bostonorthoandspine.com/` | Retrieved |
| A | Gemini | Unknown | None | No URL |
| B | Gemini | Penn Medicine | `https://www.pennmedicine.org/specialties/gynecology/menopause-care` | Retrieved |
| B | Gemini | Jefferson Health | `https://www.jeffersonhealth.org/clinical-specialties/menopause` | Retrieved |
| C | Gemini | Austin Interventional Pain | `https://www.austininterventionalpain.com/` | Retrieved |
| C | Gemini | National Interventional Pain Associates of America | `https://www.nationalinterventionalpain.com/locations/pain-management-clinic-austin-tx/` | Retrieved |
| D | Gemini | Denver Health | `https://www.denverhealth.org/services/orthopedics/sports-medicine` | Retrieved |
| D | Gemini | CU Anschutz Department of Orthopedics | `https://medschool.cuanschutz.edu/orthopedics/clinical-services/sports-medicine/services/knee` | Retrieved |
| E | Gemini | UW Medicine | `https://www.uwmedicine.org/specialties/heart-institute/cardiac-electrophysiology` | Retrieved |
| E | Gemini | Swedish Health Services | `https://www.swedish.org/locations/cherry-hill-campus/heart-vascular-arrhythmia-device-clinic` | Retrieved |
| A | Claude | Massachusetts General Hospital | `https://www.massgeneral.org/orthopaedics/spine` | Retrieved |
| A | Claude | Boston Medical Center | `https://www.bmc.org/orthopedic-surgery/spine` | Retrieved |
| B | Claude | Penn Medicine | `https://www.pennmedicine.org/specialties/gynecology/menopause-care` | Retrieved |
| B | Claude | Temple Health | `https://www.templehealth.org/services/conditions/menopause` | Retrieved |
| C | Claude | Capitol Pain Institute | `https://capitolpain.com/location/north-austin/` | Unresolved |
| C | Claude | Advanced Pain Care | `https://austinpaindoctor.com/pain-care` | Retrieved |
| D | Claude | UCHealth | `https://www.uchealth.org/locations/uchealth-cu-sports-medicine-cherry-creek/` | Unresolved |
| D | Claude | Denver Health | `https://denverhealth.org/services/orthopedics/sports-medicine` | Unresolved |
| E | Claude | UW Medicine | `https://www.uwmedicine.org/locations/cardiology-uwmc` | Retrieved |
| E | Claude | Swedish | `https://www.swedish.org/services/electrophysiology` | Retrieved |
| A | Perplexity | Mass General Brigham | `https://www.massgeneralbrigham.org/en/services/spine` | Retrieved |
| A | Perplexity | Beth Israel Deaconess Medical Center | `https://bidmc.org/services/spine` | Retrieved |
| B | Perplexity | Penn Medicine | `https://www.pennmedicine.org/specialties/gynecology/menopause-care` | Retrieved |
| B | Perplexity | Jefferson Health | `https://www.jeffersonhealth.org/clinical-specialties/menopause` | Retrieved |
| C | Perplexity | Ascension Seton | `https://healthcare.ascension.org/locations/texas/txaus/austin-seton-brain-spine-institute-physical-medicine-rehabilitation-at-1600-west-38-st` | Retrieved |
| C | Perplexity | Unknown | None | No URL |
| D | Perplexity | UCHealth | `https://www.uchealth.org/locations/uchealth-cu-sports-medicine-cherry-creek/` | Unresolved |
| D | Perplexity | Panorama Orthopedics & Spine Center | `https://www.panoramaortho.com/specialties/knee/` | Retrieved |
| E | Perplexity | Swedish Heart & Vascular | `https://www.swedish.org/services/electrophysiology` | Retrieved |
| E | Perplexity | Virginia Mason Franciscan Health | `https://www.vmfh.org/our-services/electrophysiology` | Retrieved |

## Recheck the result

Group the rows by question, remove unknowns, and intersect the three sets of names after the Swedish adjustment. Repeat with the exact URLs. The first intersection is nonempty for B and E, the second only for B.

For comparison, [a separate analysis of 20 surgical questions](surgeon-recommendations-chatgpt-gemini.md) looks at individual names. The units, prompts and platforms differ, so the two studies cannot be combined into a growth trend.

[Contact Bhagyashree about a practice or service line](https://suroliamarketing.com/contact/)
