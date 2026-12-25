/**
 * Rahnuma Sabre — Advisor directory roster
 *
 * The roster is public registry data, not a recommendation list.
 *
 * Sources (AMC registry harvested 2026-11-04; branch and broker rows checked 2026-12-25):
 * - MUFAP member registry (mutual fund / AMC side):
 *     https://www.mufap.com.pk/members.php
 *   The live page answers HTTP 403 (Cloudflare challenge) from this build host, so the
 *   member table was transcribed from the Internet Archive capture of that same page
 *   dated 2024-05-18:
 *     https://web.archive.org/web/20240518060530/https://mufap.com.pk/members.php
 *   Each name was cross-checked against the fund managers still listed on the
 *   MUFAP-derived 2026 roster; an entity that no longer appears was dropped
 *   (Interloop Asset Management Limited).
 * - PSX published online brokerage list (broker side), all 77 rows in the list's own
 *   order — a registry order, not a ranking:
 *     https://www.psx.com.pk/psx/themes/psx/uploads/List-of-Online-Brokers-13-8-24.zip
 *   linked from https://www.psx.com.pk/psx/online-only-broker
 *   The live archive URL returned HTTP 502 (DOSarrest) on 2026-12-25; the xlsx was
 *   verified from the Internet Archive capture of that exact file (HTTP 200):
 *     https://web.archive.org/web/20261001164550id_/https://www.psx.com.pk/psx/themes/psx/uploads/List-of-Online-Brokers-13-8-24.zip
 * - AMC branch offices (checked 2026-12-25), addresses as published on the AMC's own site:
 *     https://www.ublfunds.com.pk/get-in-touch/investment-centers/
 *     https://www.ublfunds.com.pk/wp-content/uploads/2026/09/Sequential-Information-UBLFM-Website-Sep-2026.pdf
 *       (UBL Fund Managers Sequential Information, dated 2026-09-29, HTTP 200)
 *     https://nit.com.pk/branches/view_branches
 *       (live page HTTP 403 from this build host; verified via Internet Archive capture
 *       https://web.archive.org/web/20240920075719id_/https://nit.com.pk/branches/view_branches,
 *       HTTP 200, and cross-checked against the live search index of the same official page)
 *
 * Names, cities and addresses are transcribed as published. No ratings, no fees, no
 * rankings, no affiliate links: Rahnuma records who is registered, never who is better.
 */

export type AdvisorKind = 'AMC' | 'Broker';

export interface Advisor {
  kind: AdvisorKind;
  name: string;
  city: string;
  /** Registry status line (membership / licence), as printed by the source. */
  licenseNote?: string;
  /** The entity's own page, only where the registry printed one. */
  url?: string;
  /** Registered address, as printed by the registry. */
  address?: string;
}

export const ADVISORS: Advisor[] = [
  {
    kind: 'AMC',
    name: 'ABL Asset Management Company Limited',
    city: 'Lahore',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.ablfunds.com',
    address: 'Plot # 14, Main Boulevard, DHA, Phase VI, Lahore.',
  },
  {
    kind: 'AMC',
    name: 'AKD Investment Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.akdinvestment.com',
    address: 'Suite # 216-217, 2nd Floor, Continental Trade Center, Block-8, Clifton, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'AL Habib Asset Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.alhabibfunds.com',
    address: '3rd Floor, Mackinnon Building, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Al Meezan Investment Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.almeezangroup.com',
    address: 'Ground Floor, Block-B, Finance and Trade Centre (FTC), Shahrah-e-Faisal, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Alfalah Asset Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.alfalahamc.com',
    address: 'Islamic Chamber of Commerce, Industry and Agriculture Building, 2nd floor, ST - 2/A, Block-9, KDA Scheme 5, Clifton, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Atlas Asset Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.atlasfunds.com.pk',
    address: 'Ground Floor, Federation House, Shahrah-e-Firdousi, Clifton, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'AWT Investments Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.awtinvestments.com',
    address: '3rd Floor, AWT Plaza, I.I Chundrgiar Road, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'BMA Investment Advisors Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.bmainvests.com',
    address: '804, 8th Floor, Uni Tower, I.I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Faysal Asset Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.faysalfunds.com',
    address: '7th Floor, West Wing, Faysal House, ST-02, Main Shahrah-e-Faisal, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'First Capital Investments Limited',
    city: 'Lahore',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.fcil.com.pk',
    address: '96-B/1, Lower Ground Floor, M.M . Alam Road, Gulberg-III, Lahore.',
  },
  {
    kind: 'AMC',
    name: 'HBL Asset Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.hblasset.com',
    address: '7th Floor, Emerald Tower, G-19, Block-5, Clifton, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'JS Investments Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.jsil.com',
    address: 'The Centre, 19th Floor, Plot # 28, SB-5, Abdullah Haroon Road, Saddar, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Lakson Investments Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.li.com.pk',
    address: 'Lakson Square, Building # 2, Sarwar Shaheed Road, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Magnus Investment Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.magnusinvestments.com',
    address: 'Office # 101, 1st Floor, Glass Tower, Frere Town, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Mahaana Wealth Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.mahaana.com',
    address: 'Office 203, 2nd Floor, The Forum, Khayaban-e-Roomi, Clifton, Karachi',
  },
  {
    kind: 'AMC',
    name: 'MCB Investment Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.mcbfunds.com',
    address: '2nd Floor, Adamjee House, I.I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.nit.com.pk',
    address: '6th Floor, National Bank Building, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'NBP Fund Management Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.nbpfunds.com',
    address: '7th Floor, Clifton Diamond Building, Block-4, Scheme # 5, Clifton, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Pak Oman Asset Management Company Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.pakomanfunds.com',
    address: '83-C, ICON House, 12th Commercial Street, Phase II Extension, D.H.A, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'Pak-Qatar Asset Management Company Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.pqamcl.com',
    address: 'Suite # G-8/9, Ground Floor, Business Arcade, Block-6, P.E.C.H.S., Shahrah-e-Faisal, Karachi',
  },
  {
    kind: 'AMC',
    name: 'UBL Fund Managers Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.ublfunds.com.pk',
    address: '4th Floor, STSM Building, Beaumont Road, Civil Lines, Karachi.',
  },
  {
    kind: 'AMC',
    name: '786 Investments Limited',
    city: 'Karachi',
    licenseNote: 'MUFAP member — asset management company',
    url: 'https://www.786Investments.com',
    address: 'G-3, Ground Floor, B.R.R. Tower, Hassan Ali Street, Off. I.I Chundrigar Road, Karachi.',
  },
  {
    kind: 'AMC',
    name: 'UBL Fund Managers Limited',
    city: 'Islamabad',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://www.ublfunds.com.pk/get-in-touch/investment-centers/',
    address: '2nd Floor, UBL Building, Jinnah Avenue, Blue Area, Islamabad',
  },
  {
    kind: 'AMC',
    name: 'UBL Fund Managers Limited',
    city: 'Islamabad',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://www.ublfunds.com.pk/get-in-touch/investment-centers/',
    address: 'Ground Floor, Plot No. 13-K, Markaz F-7, Islamabad',
  },
  {
    kind: 'AMC',
    name: 'UBL Fund Managers Limited',
    city: 'Multan',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://www.ublfunds.com.pk/get-in-touch/investment-centers/',
    address: 'Office # F-12, 1st Floor, Chen One Tower, 74 Abdali Road, Multan',
  },
  {
    kind: 'AMC',
    name: 'UBL Fund Managers Limited',
    city: 'Hyderabad',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://www.ublfunds.com.pk/get-in-touch/investment-centers/',
    address: 'UBL Civic Center, DM Office (1574), Thandi Sarak, Hyderabad',
  },
  {
    kind: 'AMC',
    name: 'UBL Fund Managers Limited',
    city: 'Faisalabad',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://www.ublfunds.com.pk/get-in-touch/investment-centers/',
    address: 'UBL Bank Square, Shop # 10, Circular Road, Faisalabad',
  },
  {
    kind: 'AMC',
    name: 'UBL Fund Managers Limited',
    city: 'Peshawar',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://www.ublfunds.com.pk/get-in-touch/investment-centers/',
    address: 'Main Saddar Road, Opposite Cant Mall Plaza, Adjacent Green Heritage Hotel, Ground Floor, Peshawar',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Quetta',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: '2-13/7 M.A.Jinnah Road, Quetta',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Sialkot',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: '9-Kashmir Centre, Kutchery Road, Sialkot',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Gujranwala',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: '42 A/B, Trust Plaza, (Ground Floor), G.T. Road. Gujaranwala',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Islamabad',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: 'Khalid Plaza, Ground Floor, Office No. 6 & 7, Blue Area, Jinnah Avenue, Islamabad',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Multan',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: '3-Gold Crest Plaza, Azmat Wasti Road, Chowk Dera Adda Multan',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Faisalabad',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: 'KOTWALI ROAD P-14, 2ND FLOOR, USMAN PLAZA, KOTWALI ROAD, Faisalabad',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Peshawar',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: 'FC Trust Building, (Ground Floor), Soneri Masjid Road Peshawar',
  },
  {
    kind: 'AMC',
    name: 'National Investment Trust Limited',
    city: 'Hyderabad',
    licenseNote: 'AMC branch office — official site, checked 2026-12-25',
    url: 'https://nit.com.pk/branches/view_branches',
    address: 'Civic Centre, Thandi Sarak, HDA Hyderabad',
  },
  {
    kind: 'Broker',
    name: 'Sherman Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.shermansecurities.com',
    address: 'Room No.501-502, 5th Floor, Continental Trade Centre, Block-VIII, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Amanah Investments Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.amanahinvestments.com',
    address: 'Room No. 123, 3rd Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Optimus Capital Management (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.optimus.pk',
    address: '1st Floor, State Life Building # 1-B,  I.I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Sakarwala Capital Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.sakarwalasecurities.com',
    address: 'Room No. 114 and 605-606, 3rd & 6th Floor, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Summit Capital (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.summitcapital.com.pk',
    address: '504-506, 5th Floor, Balad Trade Center – III, D-75, Block-7, Clifton, Karachi',
  },
  {
    kind: 'Broker',
    name: 'Ismail Iqbal Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.ismailiqbal.com',
    address: 'House No. C-94, (Main House), KDA Scheme # 1, Karsaz Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'AKD Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.akdsl.com',
    address: '602, Continental Trade Centre, Block 8, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Alpha Capital (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.alfaadhi.pk',
    address: '3rd Floor, Shaheen Chamber, KAECHS, Block 7 & 8, Shahrah-e-Faisal, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'BMA Capital Management Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.bmacapital.com',
    address: 'Level-8, Unitower, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'ASDA Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.asdalive.com',
    address: 'Room No. 406-408, 4th Floor, Stock Exchange New Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Ghani Osman Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.gosecurities.com.pk',
    address: 'Plot # 2/1-16, Pardesi House, Old Queens Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'AKY Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.aky.com.pk',
    address: 'Room No. 48, 1st Floor, Stock Exchange Building Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Surmawala Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.ssltrade.pk',
    address: 'Room No.635-636, 6th Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Time Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.timesec.pk',
    address: 'Room No.98-99, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'HH Misbah Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.hhm.com.pk',
    address: 'Room No.96-97, 2nd Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'A.H.M. Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.ahmsecurities.com',
    address: 'Room No.154, Bangalore Town, Tipu Sultan Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'IGI Finex Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.igisecurities.com.pk',
    address: 'Suite No. 701-713, 7th Floor, The Forum, G-20, Khayaban-e-Jami, Block 9, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Fortune Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.fortunesecurities.com',
    address: '3rd Floor,Razi Tower, BC-13, Block No. 9, KDA Scheme No. 5, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Next Capital Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.nextcapital.com.pk',
    address: '2nd Floor, Imperial Court Building, Dr. Ziauddin Ahmed Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Multiline Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.msltrade.com',
    address: 'Office Nos. 504-505, 5th Floor, Emerald Tower, Plot # G-19, Block-5, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Arif Habib Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.arifhabibltd.com',
    address: 'Plot # 23, 2nd Floor, Arif Habib Centre M. T. Khan Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'N.U.A. Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.nua.com.pk',
    address: 'Room No. 135-136, 3rd Floor, Stock Exchange Main Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Bawa Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.bawasecurities.com',
    address: 'Room Nos. 432-433, 4th Floor, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Nael Capital (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.naelcapital.com',
    address: 'Room No.301, 3rd Floor, Business & Finance Centre, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Dawood Equities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.dawoodequities.com',
    address: '1709, 17th Floor, Saima Trade Tower "A" I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'WE Financial Services Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.we.com.pk',
    address: 'Room No.506-508, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Al Habib Capital Markets (Pvt.) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.ahcml.com',
    address: 'GF-01, Techno City, Hasrat Mohani Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Iqbal Usman Kodvavi Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.iuks.com.pk',
    address: 'Room No.521-522, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Zafar Securities (Private) Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.zafarstocks.com',
    address: 'Room # 519, 5th Floor, LSE Building, 19-Khayaban-e-Aiwan-e-Iqbal, Lahore.',
  },
  {
    kind: 'Broker',
    name: 'Bawany Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.bawanysecurities.com.pk',
    address: 'Room No. 524, 5th Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Mohammad Munir Mohammad Ahmed Khanani Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.munirkhanani.com',
    address: 'Room Nos. 505, 623~627, 631~632, 6th Floor & 724, 7th Floor, Stock Exchange Main Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Fawad Yusuf Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.fyslonline.com',
    address: 'Room Nos. 301-304, 3rd Floor, Stock Exchange New Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Darson Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.darson.com.pk',
    address: 'Office No. 808, 8th Floor, Business & Finance Centre, I.I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Intermarket Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.imsecurities.com.pk',
    address: 'Bahria Complex-IV, (Extension Block), 5th Floor, Ch. Kahliq-uz-Zaman Road,  Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Memon Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.memonsecurities.com',
    address: 'Room No. 154, 3rd Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'FDM Capital Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.fdm.com.pk',
    address: 'Room No.620-621, 6th Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'MSMANIAR Financials (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.msmfinancials.com',
    address: 'Room No.603, 6th Floor, Business Plaza, Mumtaz Hassan Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Growth Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.growthsecurities.com.pk',
    address: 'Room No.82-83, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Seven Star Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.sevenstarsec.com',
    address: 'Room No.71, 2nd Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Standard Capital Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.scstrade.com',
    address: 'Room # M-34, Mezzanine Floor, Park Towers, Plot # 1, C.F.1-5, Shahra-e-Firdousi, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Axis Global Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.axisgloballimited.com',
    address: 'Suite # 806, 8th Floor, Business & Finance Centre, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Alfalah Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.alfalahclsa.com',
    address: '4th Floor, Block -1, Shafi Court, Plot No. CL 5/6-1, Civil Lines, Karachi',
  },
  {
    kind: 'Broker',
    name: 'Trade Smart Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.hmiha.com.pk',
    address: 'Room No. 901-903, 9th Floor, Stock Exchange New Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Taurus Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.taurus.com.pk',
    address: 'Office # 604, 6th Floor, Progressive Plaza, Beaumont Road, Civil Lines, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Y. H. Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.yhsecurities.com',
    address: 'Room No. 51, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'M.M. Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.mmsecurities.com.pk',
    address: '2nd Floor, Plot No. 9-C, Khayaban-e-Ittehad, Phase-II, Extension,  D.H.A., Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Foundation Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.fs.com.pk',
    address: 'Ground Floor, Bahria Complex II, M.T. Khan Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Adam Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.adamsecurities.com.pk',
    address: 'Room No. 806-814, 8th Floor, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Oriental Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.osl.com.pk',
    address: 'Room No.731-732, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'JS Global Capital Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.jsgcl.com',
    address: '17th  & 18th Floor, The Centre, Plot No. 28, S.B.5, Abdullah Haroon Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Rafi Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.rafionline.com',
    address: 'Room No. 1004, 10th Floor, Al-Rahim Towers, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Aba Ali Habib Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.abaalihabib.com',
    address: 'Room # 505, 5th Floor, Business Plaza, Mumtaz Hassan Road, Off: I.I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Topline Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.topline.com.pk',
    address: '8th Floor, Horizon Tower, Plot No. 2/6, Block-III, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Pearl Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.pearlsecurities.com',
    address: 'Suite No.204, 2nd Floor, Business & Finance Centre, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Spectrum Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.spectrumonline.com.pk',
    address: 'Room No.526, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'First National Equities Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.fnetrade.com',
    address: 'FNE House, 179-B, Abu Bakar Block, New Garden Town, Lahore',
  },
  {
    kind: 'Broker',
    name: 'R. T. Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.rtsecurities.com.pk',
    address: 'Building # 24-C, Khayaban-e-Nishat, DHA, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Apex Capital Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.apexcapitalsec.com',
    address: 'Room No.439-440, Stock Exchange Building, Stock Exchange Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'MRA Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.mra.com.pk',
    address: 'Room 66 1st Floor, 75 2nd Floor, 416 4th Floor, 718, 733, 738-741 7th Floor, 805 8th Floor, PSX New Building, Stock Exchange Road, Karachi',
  },
  {
    kind: 'Broker',
    name: 'Insight Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.insightsec.com.pk',
    address: 'Room No. 509, 5th Floor, Business and Finance Centre, I.I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Backers & Partners (Private) Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.backersandpartners.com',
    address: '60/1A XX Commercial, Khayaban-e-Iqbal, DHA Phase 3, Lahore.',
  },
  {
    kind: 'Broker',
    name: 'Value Stock and Commodities (Private) Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.valuestock.pk',
    address: 'Office # 200, 2nd Floor, Value Tower 13/B1 B2, Commercial Zone Ghalib Market Gulberg III, Lahore',
  },
  {
    kind: 'Broker',
    name: 'Ktrade Securities Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.kasb.com',
    address: 'Office No. 201-202, Plot No. 33-C, Bukhari Commercial Lane-13, Phase-VI, DHA, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Punjab Capital Securities (Private) Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.punjabcapital.com.pk',
    address: 'Room No. M-6, & Room No. 319-320, 3rd Floor, LSE Building, 19, Khyaban-e-Aiwan-e-Iqbal, Lahore',
  },
  {
    kind: 'Broker',
    name: 'Rahat Securities Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.rahatonline.com',
    address: 'Room # 617 & 618, 6th Floor, LSE Building,  19, Khayaban-e-Aiwan-e-Iqbal, Lahore.',
  },
  {
    kind: 'Broker',
    name: 'Integrated Equities Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.iel.net.pk',
    address: '30 Cricketers Colony, 3rd Floor, NETSOL Avenue, Ghazi Interchange Ring Road, Lahore',
  },
  {
    kind: 'Broker',
    name: 'Abbasi & Company (Private) Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.abbasiandcompany.com',
    address: '6-Shadman, Race Course Road, Lahore.',
  },
  {
    kind: 'Broker',
    name: 'Trust Securities & Brokerage Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.tsbl.com.pk',
    address: 'Suite No. 401, 4th Floor, Business & Finance Centre, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Zahid Latif Khan Securities (Private) Limited',
    city: 'Islamabad',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.zlksec.com',
    address: 'Room No.412, 4th Floor, ISE Towers, 55-B, Jinnah Avenue, Islamabad.',
  },
  {
    kind: 'Broker',
    name: 'Spinzer Equities (Private) Limited',
    city: 'Islamabad',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.spinzer.pk',
    address: 'Room No.1113, 11th Floor, ISE Towers, 55-B, Jinnah Avenue, Islamabad.',
  },
  {
    kind: 'Broker',
    name: 'Baba Equities (Private) Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.bel.com.pk',
    address: 'Room # 104 & 116, 1st Floor, (North Tower), Room # 306, 3rd Floor (South Tower), LSE Plaza, 19, Khayaban-e-Aiwan-e-Iqbal, Lahore Lahore',
  },
  {
    kind: 'Broker',
    name: 'Akik Capital (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.akikcapital.com',
    address: 'Office No. 11, Mezzanine Floor, Quality Arcade, Block 7, Clifton, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Adam Usman Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.ausecurities.com.pk',
    address: '814(A), 8th Floor, PSX Main Building, Stock Exchange  Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Chase Securities Pakistan (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.chasesecurities.com',
    address: '402, 4th Floor, Clifton Diamond Building, Block 4, Clifton Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Ocean Securities Limited',
    city: 'Lahore',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.oceansecurities.pk',
    address: 'Room No. 117-118, First Floor, LSE Plaza, 19- Khayaban-e-Aiwan-e-Iqbal, Lahore.',
  },
  {
    kind: 'Broker',
    name: 'Orbit Securities (Private) Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.orbitsecurities.com.pk',
    address: 'Suite # 1101, 11th Floor, Trade Center, Near Jung Press, I. I. Chundrigar Road, Karachi.',
  },
  {
    kind: 'Broker',
    name: 'Eclear Services Limited',
    city: 'Karachi',
    licenseNote: 'PSX online brokerage — active',
    url: 'https://www.eclear.com.pk',
    address: 'CDC House, 99-B, Block B, S.M.C.H.S., Main Shahrah-e-Faisal, Karachi – 74400.',
  },
]

/** Footnote rendered under the list — neutral, no endorsement. */
export const DIRECTORY_FOOTNOTE =
  'Public registry data — Rahnuma endorses no provider. Information only · Not investment advice.';

export const ALL_CITIES = 'All';

/** Cities present in the roster, alphabetical. */
export const ADVISOR_CITIES: readonly string[] = Array.from(
  new Set(ADVISORS.map((entry) => entry.city))
).sort();

export type AdvisorKindFilter = 'All' | AdvisorKind;

export interface AdvisorFilter {
  kind: AdvisorKindFilter;
  city: string;
  query: string;
}

export const DEFAULT_ADVISOR_FILTER: AdvisorFilter = { kind: 'All', city: ALL_CITIES, query: '' };

/** Pure filter used by the Directory screen and by the roster tests. */
export function filterAdvisors(list: readonly Advisor[], filter: AdvisorFilter): Advisor[] {
  const query = filter.query.trim().toLowerCase();
  return list.filter((entry) => {
    if (filter.kind !== 'All' && entry.kind !== filter.kind) return false;
    if (filter.city !== ALL_CITIES && entry.city !== filter.city) return false;
    if (
      query.length > 0 &&
      !entry.name.toLowerCase().includes(query) &&
      !entry.city.toLowerCase().includes(query)
    ) {
      return false;
    }
    return true;
  });
}
