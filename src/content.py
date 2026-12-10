# -*- coding: utf-8 -*-
"""
All website text, in English (en) and Bengali (bn).

To change something on the site, edit it here and run:  python3 src/build.py
Every bilingual value is written as T("English", "বাংলা").
Image and document paths are the paths they had on the old website
(peopleswelfarefoundation.org); the build copies them into /media.
"""

def T(en, bn):
    return {"en": en, "bn": bn}


# ---------------------------------------------------------------------------
# Organisation details (used in the header, footer and contact page)
# ---------------------------------------------------------------------------
ORG = {
    "name": T("People's Welfare Foundation", "পিপলস ওয়েলফেয়ার ফাউন্ডেশন"),
    "short": T("PWF", "পিডব্লিউএফ"),
    "tagline": T("Serving rural Cumilla since 2004", "২০০৪ সাল থেকে গ্রামীণ কুমিল্লার সেবায়"),
    "description": T(
        "People's Welfare Foundation (PWF) is a development organisation in Laksam, Cumilla, Bangladesh, working since 2004 on microfinance, clean water, sanitation, pre-primary education, disability support and livelihoods.",
        "পিপলস ওয়েলফেয়ার ফাউন্ডেশন (পিডব্লিউএফ) কুমিল্লার লাকসামের একটি উন্নয়ন সংস্থা, যা ২০০৪ সাল থেকে ক্ষুদ্রঋণ, নিরাপদ পানি, স্যানিটেশন, প্রাক-প্রাথমিক শিক্ষা, প্রতিবন্ধী সহায়তা ও জীবিকা উন্নয়নে কাজ করছে।",
    ),
    "address": T(
        "Head Office: Village Kaitra, Post Office Uttar Gazipur, Upazila Laksam, District Cumilla, Bangladesh",
        "প্রধান কার্যালয়: গ্রাম কৈত্রা, ডাকঘর উত্তর গাজীপুর, উপজেলা লাকসাম, জেলা কুমিল্লা, বাংলাদেশ",
    ),
    "phones": ["01712064565", "01710945924", "01817293177"],
    "email": "hoque.emdad@gmail.com",
    "hours": T("Saturday – Thursday, 8:30 AM – 5:30 PM", "শনিবার – বৃহস্পতিবার, সকাল ৮:৩০ – বিকাল ৫:৩০"),
    "hours_short": T("Sat–Thu, 8:30 AM – 5:30 PM", "শনি–বৃহস্পতি, সকাল ৮:৩০ – বিকাল ৫:৩০"),
    "closed": T("Friday: closed", "শুক্রবার: বন্ধ"),
    "logo": "pwf_admin_panel/img/logo.png",
    "favicon": "pwf_admin_panel/img/favicon.ico",
    "map_embed": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d14659.021180323085!2d91.07187426626092!3d23.288339657103485!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3754867465b38f33%3A0x404e072cc47e3d09!2sKaitra!5e0!3m2!1sen!2sbd!4v1551505291950",
    "map_link": "https://www.google.com/maps/search/?api=1&query=Kaitra%2C+Laksam%2C+Cumilla",
    "founded": 2004,
}

# Donation details. Leave a value as None until it is known;
# the Donate page then asks people to call or email instead.
DONATION = {
    "mobile_wallet": None,   # e.g. "bKash (Personal): 01XXXXXXXXX"
    "bank": None,            # e.g. "Bank: ..., Branch: ..., A/C name: ..., A/C no: ..."
}

# ---------------------------------------------------------------------------
# Menu
# ---------------------------------------------------------------------------
NAV = [
    {"label": T("Home", "হোম"), "page": "index"},
    {"label": T("About", "আমাদের সম্পর্কে"), "children": [
        {"label": T("Who we are", "আমরা কারা"), "page": "about"},
        {"label": T("At a glance", "এক নজরে"), "page": "at-a-glance"},
        {"label": T("Leadership messages", "নেতৃত্বের বার্তা"), "page": "leadership"},
        {"label": T("Governance", "পরিচালনা পর্ষদ"), "page": "governance"},
        {"label": T("Our team", "আমাদের টিম"), "page": "team"},
        {"label": T("Legal status", "আইনগত অবস্থান"), "page": "legal-status"},
    ]},
    {"label": T("Our Work", "আমাদের কার্যক্রম"), "children": [
        {"label": T("Microfinance", "ক্ষুদ্রঋণ"), "page": "microfinance"},
        {"label": T("Education", "শিক্ষা"), "page": "education"},
        {"label": T("Water & sanitation", "পানি ও স্যানিটেশন"), "page": "water-sanitation"},
        {"label": T("Completed programmes", "সম্পন্ন কর্মসূচি"), "page": "completed-programs"},
    ]},
    {"label": T("Transparency", "স্বচ্ছতা"), "page": "reports"},
    {"label": T("News & Gallery", "খবর ও গ্যালারি"), "children": [
        {"label": T("News & notices", "খবর ও বিজ্ঞপ্তি"), "page": "news"},
        {"label": T("Photo gallery", "ছবির গ্যালারি"), "page": "gallery"},
    ]},
    {"label": T("Careers", "চাকরি"), "page": "careers"},
    {"label": T("Contact", "যোগাযোগ"), "page": "contact"},
]

UI = {
    "donate": T("Donate", "সহায়তা করুন"),
    "menu": T("Menu", "মেনু"),
    "close": T("Close", "বন্ধ করুন"),
    "skip": T("Skip to content", "মূল অংশে যান"),
    "home": T("Home", "হোম"),
    "learn_more": T("Learn more", "বিস্তারিত"),
    "view_pdf": T("View PDF", "পিডিএফ দেখুন"),
    "view": T("View", "দেখুন"),
    "all_news": T("All news & notices", "সব খবর ও বিজ্ঞপ্তি"),
    "all_photos": T("View all photos", "সব ছবি দেখুন"),
    "quick_links": T("Quick links", "দ্রুত লিংক"),
    "contact_us": T("Contact us", "যোগাযোগ"),
    "office_hours": T("Office hours", "অফিস সময়"),
    "call": T("Call", "ফোন"),
    "email": T("Email", "ইমেইল"),
    "rights": T("All rights reserved.", "সর্বস্বত্ব সংরক্ষিত।"),
    "photo": T("Photo", "ছবি"),
    "name": T("Name", "নাম"),
    "designation": T("Designation", "পদবি"),
    "phone": T("Phone", "ফোন"),
    "education_q": T("Education", "শিক্ষাগত যোগ্যতা"),
    "previous": T("Previous", "আগের"),
    "next": T("Next", "পরের"),
    "place": T("Place", "স্থান"),
    "all": T("All", "সব"),
    "on_this_page": T("On this page", "এই পাতায়"),
    "not_found_title": T("Page not found", "পাতাটি পাওয়া যায়নি"),
    "not_found_text": T("The page you are looking for may have moved. Try the menu, or go back to the home page.",
                        "আপনি যে পাতাটি খুঁজছেন সেটি সরানো হতে পারে। মেনু ব্যবহার করুন অথবা হোম পাতায় ফিরে যান।"),
    "back_home": T("Back to home", "হোম পাতায় ফিরুন"),
    "lang_switch_label": T("বাংলা", "English"),
    "slideshow": T("Photos from our work", "আমাদের কাজের ছবি"),
    "main_menu": T("Main menu", "প্রধান মেনু"),
    "breadcrumb": T("You are here", "আপনি এখানে আছেন"),
    "map_title": T("Map: Kaitra, Laksam, Cumilla", "মানচিত্র: কৈত্রা, লাকসাম, কুমিল্লা"),
    "slide": T("slide", "স্লাইড"),
    "play": T("Play slideshow", "স্লাইডশো চালু করুন"),
    "pause": T("Pause slideshow", "স্লাইডশো থামান"),
}

# ---------------------------------------------------------------------------
# Partners (shown on the home page)
# ---------------------------------------------------------------------------
PARTNERS = [
    T("Palli Karma-Sahayak Foundation (PKSF)", "পল্লী কর্ম-সহায়ক ফাউন্ডেশন (পিকেএসএফ)"),
    T("BRAC", "ব্র্যাক"),
    T("Microcredit Regulatory Authority (MRA)", "মাইক্রোক্রেডিট রেগুলেটরি অথরিটি (এমআরএ)"),
    T("Bangladesh NGO Foundation", "বাংলাদেশ এনজিও ফাউন্ডেশন"),
    T("Mac Foundation", "ম্যাক ফাউন্ডেশন"),
    T("Midland Bank Ltd.", "মিডল্যান্ড ব্যাংক লিমিটেড"),
    T("Mercantile Bank Ltd.", "মার্কেন্টাইল ব্যাংক লিমিটেড"),
    T("Pubali Bank Ltd.", "পূবালী ব্যাংক লিমিটেড"),
    T("Bangladesh Commerce Bank Ltd.", "বাংলাদেশ কমার্স ব্যাংক লিমিটেড"),
    T("MIDAS Financing Ltd.", "মাইডাস ফাইন্যান্সিং লিমিটেড"),
]

# ---------------------------------------------------------------------------
# Home page
# ---------------------------------------------------------------------------
HOME = {
    "badge": T("20 years of community work", "জনকল্যাণে ২০ বছর"),
    "title": T("Better lives for families in rural Cumilla", "গ্রামীণ কুমিল্লার পরিবারগুলোর জীবনমান উন্নয়নে"),
    "lead": T(
        "Since 2004 we have worked with communities in Laksam and beyond on savings and loans, clean water, sanitation, early education, disability support and livelihoods.",
        "২০০৪ সাল থেকে লাকসাম ও আশপাশের এলাকায় সঞ্চয় ও ঋণ, নিরাপদ পানি, স্যানিটেশন, প্রাক-প্রাথমিক শিক্ষা, প্রতিবন্ধী সহায়তা ও জীবিকা উন্নয়নে আমরা কাজ করছি।",
    ),
    "cta_work": T("See our work", "আমাদের কাজ দেখুন"),
    "cta_support": T("Support us", "পাশে থাকুন"),
    "hero_image": "pwf_admin_panel/pwf_admin/images/main_slider/4162837106793b0a2c871f.jpg",
    "hero_alt": T("Loan disbursement launch at the Adda branch", "আড্ডা শাখার ঋণ বিতরণ শুভ উদ্বোধন"),
    "impact_title": T("Our reach at a glance", "এক নজরে আমাদের কাজ"),
    "impact_note": T("Figures as of June 2026.", "জুন ২০২৬ পর্যন্ত তথ্য।"),
    "impact": [
        (T("177", "১৭৭"), T("villages in 2 districts", "২টি জেলার গ্রাম")),
        (T("25,000", "২৫,০০০"), T("people reached (estimated)", "মানুষের কাছে সেবা (আনুমানিক)")),
        (T("3,959", "৩,৯৫৯"), T("microfinance members", "ক্ষুদ্রঋণ সদস্য")),
        (T("512", "৫১২"), T("children in pre-primary school", "শিশু প্রাক-প্রাথমিক বিদ্যালয়ে")),
        (T("400+", "৪০০+"), T("families with arsenic-free water", "পরিবার আর্সেনিকমুক্ত পানি পাচ্ছে")),
        (T("6,500", "৬,৫০০"), T("saplings given to 1,500 families", "চারা ১,৫০০ পরিবারে বিতরণ")),
    ],
    "about_kicker": T("Who we are", "আমরা কারা"),
    "about_title": T("A local organisation, funded mostly by its own members",
                     "একটি স্থানীয় সংগঠন, যার অর্থায়ন মূলত নিজস্ব সদস্যদের থেকে"),
    "about_text": T(
        "PWF was founded in 2004 in Kaitra village, Laksam. We started with microfinance and grew into water, sanitation, education, disability and livelihood programmes. More than 80% of our work is paid for by our own resources, loan service charges and members' savings.",
        "২০০৪ সালে লাকসামের কৈত্রা গ্রামে পিডব্লিউএফ প্রতিষ্ঠিত হয়। ক্ষুদ্রঋণ দিয়ে যাত্রা শুরু করে আমরা পানি, স্যানিটেশন, শিক্ষা, প্রতিবন্ধী সহায়তা ও জীবিকা উন্নয়নে কাজ বিস্তৃত করেছি। আমাদের কার্যক্রমের ৮০%-এর বেশি নিজস্ব তহবিল, ঋণের সার্ভিস চার্জ ও সদস্যদের সঞ্চয় থেকে পরিচালিত হয়।",
    ),
    "work_kicker": T("What we do", "আমরা যা করি"),
    "work_title": T("Our programmes", "আমাদের কার্যক্রম"),
    "programs": [
        {
            "title": T("Microfinance", "ক্ষুদ্রঋণ"),
            "text": T("Savings and loans through our branches for 3,959 members, with a 96.51% on-time repayment rate. In partnership with PKSF.",
                      "আমাদের শাখাগুলোর মাধ্যমে ৩,৯৫৯ জন সদস্যকে সঞ্চয় ও ঋণ সেবা; সময়মতো পরিশোধের হার ৯৬.৫১%। পিকেএসএফ-এর সহযোগিতায়।"),
            "image": "pwf_admin_panel/pwf_admin/images/main_slider/15486254716793afe7855cb.jpg",
            "page": "microfinance",
        },
        {
            "title": T("Education", "শিক্ষা"),
            "text": T("16 non-formal pre-primary schools in Nangalkot, run with BRAC, where 512 children are learning.",
                      "ব্র্যাকের সাথে নাঙ্গলকোটে ১৬টি উপানুষ্ঠানিক প্রাক-প্রাথমিক বিদ্যালয়, যেখানে ৫১২ শিশু পড়াশোনা করছে।"),
            "image": "pwf_admin_panel/pwf_admin/assests/images/stock/192549190265cdaf9a72bd2.jpg",
            "page": "education",
        },
        {
            "title": T("Water & Sanitation", "পানি ও স্যানিটেশন"),
            "text": T("Sanitary latrines for 295 families gave Kaitra full sanitation coverage. 30 tube wells bring arsenic-free water to 400+ families.",
                      "২৯৫টি পরিবারকে স্যানিটারি ল্যাট্রিন দেওয়ায় কৈত্রা গ্রামে শতভাগ স্যানিটেশন। ৩০টি নলকূপে ৪০০+ পরিবার আর্সেনিকমুক্ত পানি পাচ্ছে।"),
            "image": "pwf_admin_panel/pwf_admin/assests/images/stock/2780948605c7939a0202f0.jpg",
            "page": "water-sanitation",
        },
        {
            "title": T("Disability Support", "প্রতিবন্ধী সহায়তা"),
            "text": T("Wheelchairs for 10 families and, with the Upazila Social Welfare Office, assessment of 245 people with disabilities.",
                      "১০টি পরিবারকে হুইলচেয়ার প্রদান এবং উপজেলা সমাজসেবা অফিসের সাথে ২৪৫ জন প্রতিবন্ধী ব্যক্তির শনাক্তকরণ ও মূল্যায়ন।"),
            "image": "pwf_admin_panel/pwf_admin/assests/images/stock/15858669415c793a121c25d.JPG",
            "page": "completed-programs",
        },
        {
            "title": T("Entrepreneurship", "উদ্যোক্তা উন্নয়ন"),
            "text": T("Sewing training and 80 sewing machines helped 80 families earn an income as skilled workers.",
                      "সেলাই প্রশিক্ষণ ও ৮০টি সেলাই মেশিনের মাধ্যমে ৮০টি পরিবার দক্ষ কর্মী হিসেবে আয় করছে।"),
            "image": "pwf_admin_panel/pwf_admin/assests/images/stock/2527727365c7904bd746d5.jpg",
            "page": "completed-programs",
        },
        {
            "title": T("Tree Planting", "বৃক্ষরোপণ"),
            "text": T("6,500 saplings, with training, distributed to 1,500 local families.",
                      "প্রশিক্ষণসহ ১,৫০০ স্থানীয় পরিবারে ৬,৫০০ চারা বিতরণ।"),
            "image": "pwf_admin_panel/pwf_admin/assests/images/stock/16194337675c793a902abfd.JPG",
            "page": "completed-programs",
        },
    ],
    "partners_title": T("Partners & funders", "সহযোগী ও অর্থায়নকারী"),
    "news_title": T("Latest news", "সাম্প্রতিক খবর"),
    "gallery_title": T("Photo gallery", "ছবির গ্যালারি"),
    "transparency_title": T("Transparency & reports", "স্বচ্ছতা ও প্রতিবেদন"),
    "transparency_text": T("Our reports, audits and governing documents, open for anyone to read.",
                           "আমাদের প্রতিবেদন, অডিট ও পরিচালনা সংক্রান্ত নথি সবার জন্য উন্মুক্ত।"),
    "donate_title": T("Help us reach more families", "আরও পরিবারের পাশে দাঁড়াতে সহায়তা করুন"),
    "donate_text": T("Your support brings clean water, early education and a way to earn to families in rural Cumilla.",
                     "আপনার সহায়তায় গ্রামীণ কুমিল্লার পরিবারগুলো পাবে নিরাপদ পানি, শিশুদের প্রাথমিক শিক্ষা ও আয়ের সুযোগ।"),
    "careers_title": T("Work with us", "আমাদের সাথে কাজ করুন"),
    "careers_text": T("See current job openings and circulars for our branches.",
                      "আমাদের শাখাগুলোর বর্তমান নিয়োগ বিজ্ঞপ্তি ও সার্কুলার দেখুন।"),
    "careers_cta": T("View job circulars", "নিয়োগ বিজ্ঞপ্তি দেখুন"),
    "gallery_preview": [
        "pwf_admin_panel/pwf_admin/images/main_slider/118297916966e921a36e8c4.jpg",
        "pwf_admin_panel/pwf_admin/images/main_slider/182912880671f434ddd33e.jpg",
        "pwf_admin_panel/pwf_admin/images/photo_gallery/109776651764046d8ad3b08.jpg",
        "pwf_admin_panel/pwf_admin/images/photo_gallery/8368408305c967522b736a.jpg",
        "pwf_admin_panel/pwf_admin/images/photo_gallery/16991903845c9671b0c19a6.jpg",
        "pwf_admin_panel/pwf_admin/images/photo_gallery/15117255405c9673da97b2b.jpg",
    ],
}

# ---------------------------------------------------------------------------
# About: Who we are
# ---------------------------------------------------------------------------
ABOUT = {
    "title": T("Who we are", "আমরা কারা"),
    "intro": T("A community organisation from Kaitra, Laksam, working for the people of Cumilla since 2004.",
               "২০০৪ সাল থেকে কুমিল্লার মানুষের জন্য কাজ করা লাকসামের কৈত্রার একটি জনকল্যাণমূলক সংগঠন।"),
    "image": "pwf_admin_panel/img/profile_photo/1713247828_Governing Body Meeting on 13 April 2024.jpg",
    "image_alt": T("Governing Body meeting on 13 April 2024", "১৩ এপ্রিল ২০২৪ তারিখে পরিচালনা পর্ষদের সভা"),
    "paragraphs": [
        T("People’s Welfare Foundation started its journey in 2004 in Kaitra, Laksam Upazila, Cumilla District. Its first initiative — bringing about change through financial support — has become a milestone. The foundation began its microfinance activities out of deep concern for the need for radical change in the socio-economic conditions of the weaker sections of the area. Twenty successful years are the result of challenges met, the relentless effort and dedication of our employees, and the support of our valued community in every corner.",
          "পিপলস ওয়েলফেয়ার ফাউন্ডেশন ২০০৪ সালে কুমিল্লা জেলার লাকসাম উপজেলার কৈত্রা থেকে যাত্রা শুরু করে। আর্থিক সহায়তার মাধ্যমে পরিবর্তন আনার যে প্রথম উদ্যোগ সংস্থাটি নিয়েছিল, তা আজ একটি মাইলফলক। এলাকার পিছিয়ে পড়া মানুষের আর্থ-সামাজিক অবস্থার আমূল পরিবর্তনের প্রয়োজনীয়তা গভীরভাবে উপলব্ধি করে ফাউন্ডেশন তার ক্ষুদ্রঋণ কার্যক্রম শুরু করে। সফল ২০ বছরের পথচলা নানা চ্যালেঞ্জ মোকাবিলা, কর্মীদের নিরলস প্রচেষ্টা ও নিষ্ঠা এবং সর্বস্তরের সম্মানিত মানুষের সহযোগিতারই ফল।"),
        T("Bangladesh NGO Foundation has played a vital role in turning the dream of People’s Welfare Foundation into reality. Its funding helped us achieve our initial targets in sewing projects, sanitation, safe drinking water supply, goat rearing and tree plantation, all of which went smoothly.",
          "পিপলস ওয়েলফেয়ার ফাউন্ডেশনের স্বপ্নকে বাস্তবে রূপ দিতে বাংলাদেশ এনজিও ফাউন্ডেশন গুরুত্বপূর্ণ ভূমিকা পালন করেছে। তাদের অর্থায়নে সেলাই প্রকল্প, স্যানিটেশন, বিশুদ্ধ খাবার পানি সরবরাহ, ছাগল পালন ও বৃক্ষরোপণে আমাদের প্রাথমিক লক্ষ্যগুলো সফলভাবে অর্জিত হয়েছে।"),
        T("Many NGO experts now manage People’s Welfare Foundation. Respected community leaders developed its work plan and its policies, systems and approaches for good governance and internal control, to recognised standards.",
          "বর্তমানে অনেক অভিজ্ঞ এনজিও বিশেষজ্ঞ পিপলস ওয়েলফেয়ার ফাউন্ডেশন পরিচালনা করছেন। সমাজের বিশিষ্ট ব্যক্তিবর্গ সংস্থার কর্মপরিকল্পনা এবং মানসম্মত সুশাসন ও অভ্যন্তরীণ নিয়ন্ত্রণের জন্য প্রয়োজনীয় নীতি, পদ্ধতি ও কৌশল প্রণয়ন করেছেন।"),
        T("Today more than 80% of our programmes and projects are financed by our own funds, loan service charges and member savings, together with Midland Bank Ltd., Mercantile Bank Ltd., Pubali Bank Ltd., MIDAS Financing Ltd., Mac Foundation and Palli Karma-Sahayak Foundation (PKSF).",
          "বর্তমানে আমাদের কর্মসূচি ও প্রকল্পের ৮০%-এর বেশি অর্থায়ন হয় নিজস্ব তহবিল, ঋণের সার্ভিস চার্জ ও সদস্যদের সঞ্চয় থেকে, পাশাপাশি মিডল্যান্ড ব্যাংক লিমিটেড, মার্কেন্টাইল ব্যাংক লিমিটেড, পূবালী ব্যাংক লিমিটেড, মাইডাস ফাইন্যান্সিং লিমিটেড, ম্যাক ফাউন্ডেশন এবং পল্লী কর্ম-সহায়ক ফাউন্ডেশন (পিকেএসএফ) থেকে।"),
    ],
    "pillars": [
        (T("Goal", "লক্ষ্য"),
         T("The ultimate goal of People’s Welfare Foundation is the steady progress of the disadvantaged people of our society through a systematic process of socio-economic and cultural empowerment.",
           "পিপলস ওয়েলফেয়ার ফাউন্ডেশনের চূড়ান্ত লক্ষ্য হলো আর্থ-সামাজিক ও সাংস্কৃতিক ক্ষমতায়নের একটি পরিকল্পিত প্রক্রিয়ার মাধ্যমে সমাজের সুবিধাবঞ্চিত মানুষের নিরন্তর উন্নয়ন।")),
        (T("Vision", "রূপকল্প"),
         T("People’s Welfare Foundation envisions a society free of human rights violations, where social justice is ensured.",
           "পিপলস ওয়েলফেয়ার ফাউন্ডেশন এমন একটি সমাজের স্বপ্ন দেখে, যেখানে মানবাধিকার লঙ্ঘন নেই এবং সামাজিক ন্যায়বিচার নিশ্চিত।")),
        (T("Mission", "অভিলক্ষ্য"),
         T("To improve the quality of life of the target communities and of their immediate families.",
           "লক্ষ্যভুক্ত জনগোষ্ঠী ও তাদের নিকট পরিবারের জীবনমান উন্নয়ন করা।")),
    ],
}

# ---------------------------------------------------------------------------
# At a glance
# ---------------------------------------------------------------------------
GLANCE = {
    "title": T("At a glance", "এক নজরে"),
    "intro": T("Key figures for People's Welfare Foundation, as of June 2026.",
               "জুন ২০২৬ পর্যন্ত পিপলস ওয়েলফেয়ার ফাউন্ডেশনের প্রধান তথ্য।"),
    "tables": [
        (T("Program coverage", "কর্মসূচির আওতা"), [
            (T("Districts", "জেলা"), T("2", "২")),
            (T("Upazilas", "উপজেলা"), T("8", "৮")),
            (T("Unions", "ইউনিয়ন"), T("45", "৪৫")),
            (T("Villages", "গ্রাম"), T("177", "১৭৭")),
            (T("Population covered (est.)", "আওতাভুক্ত জনসংখ্যা (আনুমানিক)"), T("25,000", "২৫,০০০")),
        ]),
        (T("Microfinance program", "ক্ষুদ্রঋণ কর্মসূচি"), [
            (T("No. of branches", "শাখার সংখ্যা"), T("5", "৫")),
            (T("No. of members", "সদস্য সংখ্যা"), T("3,959", "৩,৯৫৯")),
            (T("No. of borrowers", "ঋণগ্রহীতার সংখ্যা"), T("2,946", "২,৯৪৬")),
            (T("Member savings (BDT)", "সদস্যদের সঞ্চয় (টাকা)"), T("48,652,342", "৪,৮৬,৫২,৩৪২")),
            (T("Loan disbursed, cumulative (BDT)", "ক্রমপুঞ্জিত ঋণ বিতরণ (টাকা)"), T("1,291,318,000", "১,২৯,১৩,১৮,০০০")),
            (T("Loan outstanding (BDT)", "ঋণ স্থিতি (টাকা)"), T("160,599,565", "১৬,০৫,৯৯,৫৬৫")),
            # NOTE: this figure is written as "145,563,91" on the old website. Please check and correct it.
            (T("Overdue (BDT)", "মেয়াদোত্তীর্ণ ঋণ (টাকা)"), T("145,563,91", "১৪৫,৫৬৩,৯১")),
            (T("On-time recovery (OTR)", "সময়মতো আদায়ের হার (ওটিআর)"), T("96.51%", "৯৬.৫১%")),
            (T("Cumulative recovery rate (CRR)", "ক্রমপুঞ্জিত আদায়ের হার (সিআরআর)"), T("98.73%", "৯৮.৭৩%")),
        ]),
        (T("Other programs", "অন্যান্য কর্মসূচি"), [
            (T("Sanitary latrines installed", "স্থাপিত স্যানিটারি ল্যাট্রিন"), T("295", "২৯৫")),
            (T("Tube wells installed", "স্থাপিত নলকূপ"), T("30", "৩০")),
            (T("Sewing machines", "সেলাই মেশিন"), T("80", "৮০")),
            (T("Wheelchairs distributed", "বিতরণকৃত হুইলচেয়ার"), T("10", "১০")),
            (T("Goats distributed", "বিতরণকৃত ছাগল"), T("50", "৫০")),
            (T("Tree saplings distributed", "বিতরণকৃত গাছের চারা"), T("6,500", "৬,৫০০")),
        ]),
        (T("Pre-schooling", "প্রাক-প্রাথমিক শিক্ষা"), [
            (T("No. of schools", "বিদ্যালয়ের সংখ্যা"), T("16", "১৬")),
            (T("No. of teachers", "শিক্ষকের সংখ্যা"), T("16", "১৬")),
            (T("No. of students", "শিক্ষার্থীর সংখ্যা"), T("512", "৫১২")),
        ]),
    ],
}

# ---------------------------------------------------------------------------
# Leadership messages (Founder, Executive Director)
# ---------------------------------------------------------------------------
LEADERSHIP = {
    "title": T("Leadership messages", "নেতৃত্বের বার্তা"),
    "intro": T("Messages from our founder and our Executive Director.",
               "আমাদের প্রতিষ্ঠাতা ও নির্বাহী পরিচালকের বার্তা।"),
    "messages": [
        {
            "id": "founder",
            "heading": T("Message from our Founder", "প্রতিষ্ঠাতার বার্তা"),
            "name": T("Md. Emdadul Hoque", "মোঃ এমদাদুল হক"),
            "role": T("Founder", "প্রতিষ্ঠাতা"),
            "email": "hoque.emdad@gmail.com",
            "image": "pwf_admin_panel/img/founder_photo/1713247346_PKSF Agreement on 2nd December 2022.jpg",
            "image_alt": T("PKSF agreement, December 2022", "পিকেএসএফ চুক্তি, ডিসেম্বর ২০২২"),
            "paragraphs": [
                T("People’s Welfare Foundation started its journey from Kaitra, Laksam Upazila, Comilla District, in 2004. Its first initiative — bringing change through financial support — is now a milestone. The foundation began its microfinance activities out of deep concern for the needs of the weaker sections of the area and for radical change in their socio-economic conditions. Sixteen successful years are the result of challenges met, and of the relentless effort and dedication of our employees and our valued community in every corner.",
                  "পিপলস ওয়েলফেয়ার ফাউন্ডেশন ২০০৪ সালে কুমিল্লা জেলার লাকসাম উপজেলার কৈত্রা থেকে যাত্রা শুরু করে। আর্থিক সহায়তার মাধ্যমে পরিবর্তন আনার যে প্রথম উদ্যোগ, তা আজ একটি মাইলফলক। এলাকার পিছিয়ে পড়া মানুষের প্রয়োজন এবং তাদের আর্থ-সামাজিক অবস্থার আমূল পরিবর্তনের কথা গভীরভাবে ভেবে ফাউন্ডেশন ক্ষুদ্রঋণ কার্যক্রম শুরু করে। সফল ১৬ বছরের পথচলা নানা চ্যালেঞ্জ মোকাবিলা, কর্মীদের নিরলস প্রচেষ্টা ও নিষ্ঠা এবং সর্বস্তরের সম্মানিত মানুষের সহযোগিতার ফল।"),
                T("Bangladesh NGO Foundation played a very important role in turning the dream of People’s Welfare Foundation into action. Its funding helped us achieve our initial targets in sewing projects, sanitation, safe drinking water supply, goat rearing and tree plantation, which are going ahead smoothly. People’s Welfare Foundation is now managed by a good number of NGO experts; respected community groups developed its work plan, departments, policies, systems and approaches for overall good governance and internal control to standard.",
                  "পিপলস ওয়েলফেয়ার ফাউন্ডেশনের স্বপ্নকে বাস্তবে রূপ দিতে বাংলাদেশ এনজিও ফাউন্ডেশন অত্যন্ত গুরুত্বপূর্ণ ভূমিকা রেখেছে। তাদের অর্থায়নে সেলাই প্রকল্প, স্যানিটেশন, বিশুদ্ধ খাবার পানি সরবরাহ, ছাগল পালন ও বৃক্ষরোপণে আমাদের প্রাথমিক লক্ষ্যগুলো অর্জিত হয়েছে এবং কার্যক্রম সুষ্ঠুভাবে এগিয়ে চলছে। বর্তমানে অনেক অভিজ্ঞ এনজিও বিশেষজ্ঞ ফাউন্ডেশন পরিচালনা করছেন; সমাজের বিশিষ্টজনেরা সার্বিক সুশাসন ও মানসম্মত অভ্যন্তরীণ নিয়ন্ত্রণের জন্য এর কর্মপরিকল্পনা, বিভাগ, নীতি, পদ্ধতি ও কৌশল প্রণয়ন করেছেন।"),
                T("We are grateful to Bangladesh NGO Foundation, the Microcredit Regulatory Authority (MRA), MAC Foundation, Bangladesh Commerce Bank Ltd., Midland Bank Ltd., Mercantile Bank Ltd. and Midas Finance Ltd., Comilla, to the tireless efforts of our Governing Body and General Body members, and to all well-wishers for their support and cooperation in reaching our goal.",
                  "আমাদের লক্ষ্য অর্জনে সহযোগিতা ও সমর্থনের জন্য আমরা বাংলাদেশ এনজিও ফাউন্ডেশন, মাইক্রোক্রেডিট রেগুলেটরি অথরিটি (এমআরএ), ম্যাক ফাউন্ডেশন, বাংলাদেশ কমার্স ব্যাংক লিমিটেড, মিডল্যান্ড ব্যাংক লিমিটেড, মার্কেন্টাইল ব্যাংক লিমিটেড ও মাইডাস ফাইন্যান্স লিমিটেড, কুমিল্লার প্রতি কৃতজ্ঞ। পরিচালনা পর্ষদ ও সাধারণ পর্ষদের সদস্যদের অক্লান্ত পরিশ্রম এবং সকল শুভানুধ্যায়ীর প্রতিও আমরা কৃতজ্ঞ।"),
                T("Like every year, we publish an Annual Report, in compliance with regulatory requirements and our policy of openly sharing information with our valued beneficiaries and patrons. It brings together our achievements, the projects completed in the financial period, ongoing projects, future plans and much more. My heartfelt thanks to everyone who, directly or indirectly, helps the foundation achieve its targets.",
                  "প্রতি বছরের মতো নিয়ন্ত্রক সংস্থার শর্ত পরিপালন এবং সুবিধাভোগী ও পৃষ্ঠপোষকদের কাছে তথ্য প্রকাশের নীতির অংশ হিসেবে আমরা বার্ষিক প্রতিবেদন প্রকাশ করি। এতে অর্থবছরের অর্জন, সম্পন্ন প্রকল্প, চলমান প্রকল্প, ভবিষ্যৎ পরিকল্পনা ও আরও অনেক কিছু তুলে ধরা হয়। ফাউন্ডেশনের লক্ষ্য অর্জনে প্রত্যক্ষ ও পরোক্ষভাবে যুক্ত সকলের প্রতি রইল আমার আন্তরিক ধন্যবাদ।"),
            ],
        },
        {
            "id": "ceo",
            "heading": T("Message from the Executive Director", "নির্বাহী পরিচালকের বার্তা"),
            "name": T("Md. Emdadul Hoque", "মোঃ এমদাদুল হক"),
            "role": T("Executive Director", "নির্বাহী পরিচালক"),
            "email": "hoque.emdad@gmail.com",
            "image": "pwf_admin_panel/img/founder_photo/1674544835_Md Emdadul Hoque.jpg",
            "image_alt": T("Md. Emdadul Hoque", "মোঃ এমদাদুল হক"),
            "paragraphs": [
                T("It is time to look back 21 years, to when we planted a seed named People’s Welfare Foundation with a few tender leaves. Over the years it has grown into a tree, through many challenges, problems, limitations and global financial threats. I am delighted to say that the success of People’s Welfare Foundation has gone further than we dreamt.",
                  "২১ বছর আগে যখন আমরা কয়েকটি কচি পাতাসহ পিপলস ওয়েলফেয়ার ফাউন্ডেশন নামের একটি বীজ রোপণ করেছিলাম, আজ সেই দিনের কথা ফিরে ভাবার সময়। নানা চ্যালেঞ্জ, সমস্যা, সীমাবদ্ধতা ও বৈশ্বিক আর্থিক ঝুঁকি পেরিয়ে বছরের পর বছর ধরে সেটি আজ একটি বৃক্ষে পরিণত হয়েছে। আনন্দের সাথে জানাচ্ছি, পিপলস ওয়েলফেয়ার ফাউন্ডেশনের সাফল্য আমাদের স্বপ্নকেও ছাড়িয়ে গেছে।"),
                T("Up to the last financial year, the foundation covered 150 villages, 37 unions, 3,426 members and 2,564 borrowers. Members' savings in Laksam, Barura, Sadar South, Nangalkot, Lalmai and Chauddagram under Cumilla District reached BDT 32,426,554. For the year ended 31 March 2025, People’s Welfare Foundation disbursed loans of BDT 22,255,000, and loans outstanding stood at BDT 120,643,560. This achievement, and the chance to take on new challenges, energise us to work harder for future success and growth.",
                  "গত অর্থবছর পর্যন্ত ফাউন্ডেশনের কার্যক্রম ১৫০টি গ্রাম, ৩৭টি ইউনিয়ন, ৩,৪২৬ জন সদস্য ও ২,৫৬৪ জন ঋণগ্রহীতার কাছে পৌঁছেছে। কুমিল্লা জেলার লাকসাম, বরুড়া, সদর দক্ষিণ, নাঙ্গলকোট, লালমাই ও চৌদ্দগ্রামের সদস্যদের সঞ্চয় স্থিতি দাঁড়িয়েছে ৩,২৪,২৬,৫৫৪ টাকা। ৩১ মার্চ ২০২৫ সমাপ্ত বছরে পিপলস ওয়েলফেয়ার ফাউন্ডেশন ২,২২,৫৫,০০০ টাকা ঋণ বিতরণ করেছে এবং ঋণ স্থিতি ১২,০৬,৪৩,৫৬০ টাকা। এই অর্জন এবং নতুন চ্যালেঞ্জ গ্রহণের সুযোগ ভবিষ্যৎ সাফল্য ও উন্নয়নের জন্য আমাদের আরও কঠোর পরিশ্রমে উদ্বুদ্ধ করে।"),
                T("We are very grateful to the Microcredit Regulatory Authority (MRA), Mac Foundation, Bangladesh NGO Foundation, Palli Karma-Sahayak Foundation (PKSF), Bangladesh Commerce Bank Ltd., Midland Bank Ltd., Pubali Bank Ltd., other commercial banks, the local administration, Upazila Nirbahi Officers, Members of Parliament, local Union Chairmen and the Deputy Commissioner of Cumilla for their generous contributions and helping hand. I extend my gratitude to our honourable Governing Body members, General Body members, donors, partners, well-wishers and valued beneficiaries. May Allah bless all of us in these collective efforts!",
                  "উদার সহযোগিতা ও সহায়তার জন্য আমরা মাইক্রোক্রেডিট রেগুলেটরি অথরিটি (এমআরএ), ম্যাক ফাউন্ডেশন, বাংলাদেশ এনজিও ফাউন্ডেশন, পল্লী কর্ম-সহায়ক ফাউন্ডেশন (পিকেএসএফ), বাংলাদেশ কমার্স ব্যাংক লিমিটেড, মিডল্যান্ড ব্যাংক লিমিটেড, পূবালী ব্যাংক লিমিটেড, অন্যান্য বাণিজ্যিক ব্যাংক, স্থানীয় প্রশাসন, উপজেলা নির্বাহী অফিসার, সংসদ সদস্য, স্থানীয় ইউনিয়ন চেয়ারম্যান এবং কুমিল্লার জেলা প্রশাসকের প্রতি গভীরভাবে কৃতজ্ঞ। আমাদের সম্মানিত পরিচালনা পর্ষদ ও সাধারণ পর্ষদের সদস্য, দাতা, অংশীদার, শুভানুধ্যায়ী ও সুবিধাভোগীদের প্রতি আন্তরিক কৃতজ্ঞতা জানাই। আল্লাহ আমাদের সম্মিলিত প্রচেষ্টায় বরকত দান করুন!"),
            ],
        },
    ],
}

# ---------------------------------------------------------------------------
# Governance: Governing Body and General Body
# ---------------------------------------------------------------------------
_ROLE = {
    "chair": T("Chairman", "চেয়ারম্যান"),
    "vice": T("Vice Chairman", "ভাইস চেয়ারম্যান"),
    "treasurer": T("Treasurer", "কোষাধ্যক্ষ"),
    "member": T("Member", "সদস্য"),
    "general": T("General Member", "সাধারণ সদস্য"),
    "secretary": T("Secretary and Executive Director", "সাধারণ সম্পাদক ও নির্বাহী পরিচালক"),
}

_BIO = {
    "nazrul": T("Md. Kazi Nazrul Islam is an Electrical Engineer at Spectra Engineers Limited, and also supervises the Elevated Expressway Project in Chittagong for Max Infrastructure Limited. Before that he was Maintenance Electrical Engineer in charge at Badkook Building & Contracting Company in Saudi Arabia. He has 18 years of engineering experience with national and international companies at home and abroad, and holds a B.Sc. in Engineering and an MBA in Marketing.",
                "মোঃ কাজী নজরুল ইসলাম স্পেকট্রা ইঞ্জিনিয়ার্স লিমিটেডে ইলেকট্রিক্যাল ইঞ্জিনিয়ার হিসেবে কর্মরত এবং ম্যাক্স ইনফ্রাস্ট্রাকচার লিমিটেডের চট্টগ্রাম এলিভেটেড এক্সপ্রেসওয়ে প্রকল্প তত্ত্বাবধান করছেন। এর আগে তিনি সৌদি আরবের বাদকুক বিল্ডিং অ্যান্ড কন্ট্রাক্টিং কোম্পানিতে মেইনটেন্যান্স ইলেকট্রিক্যাল ইঞ্জিনিয়ার (ইনচার্জ) ছিলেন। দেশ-বিদেশের জাতীয় ও আন্তর্জাতিক প্রতিষ্ঠানে প্রকৌশল বিভাগে তাঁর ১৮ বছরের অভিজ্ঞতা রয়েছে। তিনি বি.এসসি ইঞ্জিনিয়ারিং ও মার্কেটিংয়ে এমবিএ ডিগ্রিধারী।"),
    "anis": T("Mohammad Anisur Rahman is Assistant Director (Finance and Accounts) at POPI. He previously worked at UDDIPAN, Shakti Foundation and IDP as Deputy Head of Finance. Besides supervising overall financial matters, his role there spanned a broad range as financial planner, analyst, leader, administrator and custodian of UDDIPAN. He has 27 years of experience in microfinance and the financial sector in Bangladesh and holds an MBA in Finance.",
              "মোহাম্মদ আনিসুর রহমান পপি (POPI)-এর সহকারী পরিচালক (অর্থ ও হিসাব) হিসেবে কর্মরত। এর আগে তিনি উদ্দীপন, শক্তি ফাউন্ডেশন ও আইডিপি-তে উপ-প্রধান (অর্থ) হিসেবে কাজ করেছেন। সার্বিক আর্থিক বিষয় তত্ত্বাবধানের পাশাপাশি তিনি উদ্দীপনের আর্থিক পরিকল্পনাবিদ, বিশ্লেষক, নেতৃত্বদানকারী, প্রশাসক ও তত্ত্বাবধায়ক হিসেবে বিস্তৃত দায়িত্ব পালন করেছেন। বাংলাদেশের ক্ষুদ্রঋণ ও আর্থিক খাতে তাঁর ২৭ বছরের অভিজ্ঞতা রয়েছে। তিনি ফিন্যান্সে এমবিএ ডিগ্রিধারী।"),
    "mahmuda": T("Mrs. Mahmuda Akter holds an Honours degree from National University. Her father was a school headmaster. She works as an Assistant Teacher at a primary school and serves as a Governing Body member of this MFI.",
                 "মিসেস মাহমুদা আক্তার জাতীয় বিশ্ববিদ্যালয় থেকে অনার্স ডিগ্রি অর্জন করেছেন। তাঁর বাবা একটি বিদ্যালয়ের প্রধান শিক্ষক ছিলেন। তিনি একটি প্রাথমিক বিদ্যালয়ে সহকারী শিক্ষক হিসেবে কর্মরত এবং এই ক্ষুদ্রঋণ প্রতিষ্ঠানের পরিচালনা পর্ষদের সদস্য।"),
    "rokeya": T("Mrs. Rokeya Begum earned a Bachelor's degree from Nawab Faizunnessa Govt. College, Laksam, under Chittagong University, and also holds a B.Ed. Her father was an Inspector with the Power Development Board. She is a senior teacher at Norpaty High School, Laksam, Comilla, and serves as a Governing Body member of this MFI.",
                "মিসেস রোকেয়া বেগম চট্টগ্রাম বিশ্ববিদ্যালয়ের অধীনে লাকসামের নবাব ফয়জুন্নেছা সরকারি কলেজ থেকে স্নাতক এবং বি.এড ডিগ্রি অর্জন করেছেন। তাঁর বাবা বিদ্যুৎ উন্নয়ন বোর্ডে পরিদর্শক ছিলেন। তিনি কুমিল্লার লাকসামের নরপাটি উচ্চ বিদ্যালয়ে সিনিয়র শিক্ষক হিসেবে কর্মরত এবং এই ক্ষুদ্রঋণ প্রতিষ্ঠানের পরিচালনা পর্ষদের সদস্য।"),
    "kader": T("Md. Abdul Kader is Coordinator and Head of the Microfinance Program at SHESHU. He previously worked as an Officer at Grameen Bank. He has 30 years of experience in microfinance and the financial sector in Bangladesh, and also provides consultancy to microfinance institutions across the country.",
               "মোঃ আব্দুল কাদের শিশু (SHESHU)-এর ক্ষুদ্রঋণ কর্মসূচির সমন্বয়কারী ও প্রধান হিসেবে কর্মরত। এর আগে তিনি গ্রামীণ ব্যাংকে অফিসার হিসেবে কাজ করেছেন। বাংলাদেশের ক্ষুদ্রঋণ ও আর্থিক খাতে তাঁর ৩০ বছরের অভিজ্ঞতা রয়েছে এবং তিনি দেশের বিভিন্ন ক্ষুদ্রঋণ প্রতিষ্ঠানে পরামর্শক হিসেবেও কাজ করেন।"),
    "akram": T("Md. Akramul Hoque holds a Bachelor's degree from National University. His father was a school headmaster. He works as Deputy Manager (MIS) at the microfinance institution UDDIPAN and serves as a Governing Body member of this MFI.",
               "মোঃ আকরামুল হক জাতীয় বিশ্ববিদ্যালয় থেকে স্নাতক ডিগ্রি অর্জন করেছেন। তাঁর বাবা একটি বিদ্যালয়ের প্রধান শিক্ষক ছিলেন। তিনি ক্ষুদ্রঋণ প্রতিষ্ঠান উদ্দীপনে উপ-ব্যবস্থাপক (এমআইএস) হিসেবে কর্মরত এবং এই ক্ষুদ্রঋণ প্রতিষ্ঠানের পরিচালনা পর্ষদের সদস্য।"),
    "emdad": T("Md. Emdadul Hoque holds a Master's in Management from Chittagong University and an MBA in Finance from Bangladesh University. He was Senior Director and Head of the Microfinance Program at Shakti Foundation, and before that Head of Finance and Microfinance at BRAC, UDDIPAN, CNRS and SAJIDA Foundation. He has 32 years of experience in microfinance and the financial sector in Bangladesh. Microfinance institutions have consulted him on their business plans, and government bodies have consulted him on microfinance policy and poverty alleviation strategy. He is the Executive Director of People's Welfare Foundation.",
               "মোঃ এমদাদুল হক চট্টগ্রাম বিশ্ববিদ্যালয় থেকে ব্যবস্থাপনায় স্নাতকোত্তর এবং বাংলাদেশ ইউনিভার্সিটি থেকে ফিন্যান্সে এমবিএ ডিগ্রি অর্জন করেছেন। তিনি শক্তি ফাউন্ডেশনের সিনিয়র পরিচালক ও ক্ষুদ্রঋণ কর্মসূচির প্রধান ছিলেন; এর আগে ব্র্যাক, উদ্দীপন, সিএনআরএস ও সাজিদা ফাউন্ডেশনে অর্থ ও ক্ষুদ্রঋণ বিভাগের প্রধান হিসেবে কাজ করেছেন। বাংলাদেশের ক্ষুদ্রঋণ ও আর্থিক খাতে তাঁর ৩২ বছরের অভিজ্ঞতা রয়েছে। বিভিন্ন ক্ষুদ্রঋণ প্রতিষ্ঠান তাদের ব্যবসায়িক পরিকল্পনা প্রণয়নে এবং সংশ্লিষ্ট সরকারি সংস্থাগুলো ক্ষুদ্রঋণ নীতি ও দারিদ্র্য বিমোচন কৌশল পর্যালোচনায় তাঁর পরামর্শ নিয়েছে। বর্তমানে তিনি পিপলস ওয়েলফেয়ার ফাউন্ডেশনের নির্বাহী পরিচালক।"),
    "fatema": T("Kazi Fatema Begum earned a Bachelor's degree from Nawab Faizunnessa Govt. College, Laksam, under Chittagong University, and also holds a B.Ed. Her father was an Inspector with the Power Development Board. She was a senior teacher at Barigawn Girls High School, Laksam, Cumilla, from 1 January 1993 to 31 December 2004, and is a member of the General Body of this MFI.",
                "কাজী ফাতেমা বেগম চট্টগ্রাম বিশ্ববিদ্যালয়ের অধীনে লাকসামের নবাব ফয়জুন্নেছা সরকারি কলেজ থেকে স্নাতক এবং বি.এড ডিগ্রি অর্জন করেছেন। তাঁর বাবা বিদ্যুৎ উন্নয়ন বোর্ডে পরিদর্শক ছিলেন। তিনি ১ জানুয়ারি ১৯৯৩ থেকে ৩১ ডিসেম্বর ২০০৪ পর্যন্ত কুমিল্লার লাকসামের বড়িগাঁও বালিকা উচ্চ বিদ্যালয়ে সিনিয়র শিক্ষক ছিলেন এবং এই ক্ষুদ্রঋণ প্রতিষ্ঠানের সাধারণ পর্ষদের সদস্য।"),
    "shariful": T("Mohammad Shariful Islam holds an MBA from Islamic University, Kushtia, and a Diploma in HRM. His father was a Non-Commissioned Officer in the Bangladesh Army. He is an Associate Professor at Bangladesh Army International University of Science and Technology (BAIUST), Cumilla.",
                  "মোহাম্মদ শরীফুল ইসলাম কুষ্টিয়ার ইসলামী বিশ্ববিদ্যালয় থেকে এমবিএ এবং এইচআরএম-এ ডিপ্লোমা অর্জন করেছেন। তাঁর বাবা বাংলাদেশ সেনাবাহিনীর নন-কমিশন্ড অফিসার ছিলেন। তিনি কুমিল্লার বাংলাদেশ আর্মি ইন্টারন্যাশনাল ইউনিভার্সিটি অব সায়েন্স অ্যান্ড টেকনোলজি (বাউস্ট)-এ সহযোগী অধ্যাপক হিসেবে কর্মরত।"),
    "jaber": T("Al Jaber Mahmud is a Ph.D. student in Electrical and Computer Engineering at George Mason University, Virginia, USA, and a Research Assistant at the Multi-agent Intelligence, Control, and Optimization (MICO) Lab. His work focuses on multi-human, multi-robot interaction, optimization and control theory. He completed his B.Sc. in Electrical and Electronic Engineering at the Islamic University of Technology, Bangladesh, in 2022.",
               "আল জাবের মাহমুদ যুক্তরাষ্ট্রের ভার্জিনিয়ার জর্জ ম্যাসন ইউনিভার্সিটিতে ইলেকট্রিক্যাল ও কম্পিউটার ইঞ্জিনিয়ারিংয়ে পিএইচডি গবেষক এবং মাল্টি-এজেন্ট ইন্টেলিজেন্স, কন্ট্রোল অ্যান্ড অপটিমাইজেশন (MICO) ল্যাবের রিসার্চ অ্যাসিস্ট্যান্ট। তাঁর গবেষণার বিষয় বহু-মানুষ ও বহু-রোবটের মিথস্ক্রিয়া, অপটিমাইজেশন ও কন্ট্রোল থিওরি। তিনি ২০২২ সালে ইসলামিক ইউনিভার্সিটি অব টেকনোলজি থেকে ইলেকট্রিক্যাল অ্যান্ড ইলেকট্রনিক ইঞ্জিনিয়ারিংয়ে বি.এসসি সম্পন্ন করেন।"),
    "social_uddipan": T("Social work; retired from UDDIPAN.", "সমাজসেবা; উদ্দীপন থেকে অবসরপ্রাপ্ত।"),
    "private": T("Private service.", "বেসরকারি চাকরি।"),
    "social": T("Social work.", "সমাজসেবা।"),
    "private_uddipan": T("Private service at UDDIPAN.", "উদ্দীপনে বেসরকারি চাকরি।"),
    "teacher": T("School teacher.", "স্কুল শিক্ষক।"),
    "private_shakti": T("Private service at Shakti Foundation.", "শক্তি ফাউন্ডেশনে বেসরকারি চাকরি।"),
}
_KADER_DEGREE = T(" He has a Bachelor's degree from Chittagong University.", " তিনি চট্টগ্রাম বিশ্ববিদ্যালয় থেকে স্নাতক ডিগ্রি অর্জন করেছেন।")

_P = "pwf_admin_panel/pwf_admin/assests/images/stock/"

GOVERNING_BODY = [
    (T("Md. Kazi Nazrul Islam", "মোঃ কাজী নজরুল ইসলাম"), _ROLE["chair"], _P + "10733171085f5f9a2183c8f.jpg", _BIO["nazrul"]),
    (T("Md. Abdul Kader", "মোঃ আব্দুল কাদের"), _ROLE["vice"], _P + "1099488345f5f9d9bd4a2f.jpg", _BIO["kader"]),
    (T("Md. Emdadul Hoque", "মোঃ এমদাদুল হক"), _ROLE["secretary"], _P + "743106660638f5c442fde6.jpg", _BIO["emdad"]),
    (T("Mohammad Anisur Rahman", "মোহাম্মদ আনিসুর রহমান"), _ROLE["treasurer"], _P + "13558575235c5eb529392e3.jpg", _BIO["anis"]),
    (T("Mrs. Mahmuda Akter", "মিসেস মাহমুদা আক্তার"), _ROLE["member"], _P + "16730786725c5eb5ae89580.jpg", _BIO["mahmuda"]),
    (T("Mrs. Rokeya Begum", "মিসেস রোকেয়া বেগম"), _ROLE["member"], _P + "17866188715c5eb6250208e.jpg", _BIO["rokeya"]),
    (T("Md. Akramul Hoque", "মোঃ আকরামুল হক"), _ROLE["member"], _P + "8827866286547a2fdb5bcd.jpg", _BIO["akram"]),
]

GENERAL_BODY = [
    (T("Md. Kazi Nazrul Islam", "মোঃ কাজী নজরুল ইসলাম"), _ROLE["chair"], _P + "17764541545f5f9548cdf56.jpg", _BIO["nazrul"]),
    (T("Md. Emdadul Hoque", "মোঃ এমদাদুল হক"), _ROLE["secretary"], _P + "1794742153638f5c743692c.jpg", _BIO["emdad"]),
    (T("Mohammad Anisur Rahman", "মোহাম্মদ আনিসুর রহমান"), _ROLE["treasurer"], _P + "11861289625c5ebe82ef1c3.jpg", _BIO["anis"]),
    (T("Kazi Fatema Begum", "কাজী ফাতেমা বেগম"), _ROLE["member"], _P + "12991924445c5eba3850b07.jpg", _BIO["fatema"]),
    (T("Mohammad Shariful Islam", "মোহাম্মদ শরীফুল ইসলাম"), _ROLE["member"], _P + "17384165245c5ebeb160e75.jpg", _BIO["shariful"]),
    (T("Mrs. Mahmuda Akter", "মিসেস মাহমুদা আক্তার"), _ROLE["member"], _P + "3349412065c5ebee683e0c.jpg", _BIO["mahmuda"]),
    (T("Mrs. Rokeya Begum", "মিসেস রোকেয়া বেগম"), _ROLE["member"], _P + "12145842215c5ebf27e9750.jpg", _BIO["rokeya"]),
    (T("Md. Moklesur Rahman", "মোঃ মোখলেছুর রহমান"), _ROLE["member"], _P + "18982823785c5ebfe11df7d.jpg", _BIO["social_uddipan"]),
    (T("Md. Rezaul Haque", "মোঃ রেজাউল হক"), _ROLE["member"], _P + "14709193265c5ec01fdbbd0.jpg", _BIO["private"]),
    (T("Qumaruzzaman Chowdhury", "কামরুজ্জামান চৌধুরী"), _ROLE["member"], _P + "19088819125c5ec0528c5d7.jpg", _BIO["social_uddipan"]),
    (T("Hosneara Begum", "হোসনেয়ারা বেগম"), _ROLE["member"], _P + "7887709805c5ec0805f938.jpg", _BIO["social"]),
    (T("Nazma Akter", "নাজমা আক্তার"), _ROLE["member"], _P + "5732109555c5ec0af26ce6.jpg", _BIO["social"]),
    (T("Zahidul Islam", "জাহিদুল ইসলাম"), _ROLE["member"], _P + "12998228645c5ec0e876448.jpg", _BIO["private_uddipan"]),
    (T("Nahida Yasmin", "নাহিদা ইয়াসমিন"), _ROLE["member"], _P + "6328037615c5ec1161e933.jpg", _BIO["social"]),
    (T("Md. Abdul Kader", "মোঃ আব্দুল কাদের"), _ROLE["member"], _P + "8159462065c5ec1436f1c8.jpg",
     T(_BIO["kader"]["en"] + _KADER_DEGREE["en"], _BIO["kader"]["bn"] + _KADER_DEGREE["bn"])),
    (T("Md. Akramul Hoque", "মোঃ আকরামুল হক"), _ROLE["member"], _P + "12735134645c5ec1fbb7e7c.jpg", _BIO["akram"]),
    (T("Mohammad Shahab Uddin", "মোহাম্মদ শাহাব উদ্দিন"), _ROLE["member"], _P + "13407593525c5ec23e3e40c.jpg", _BIO["social"]),
    (T("Masudur Rahman", "মাসুদুর রহমান"), _ROLE["member"], _P + "21433573995c5ec26cc1f69.jpg", _BIO["social"]),
    (T("Fahamida Nasrin", "ফাহমিদা নাসরিন"), _ROLE["member"], _P + "8714470266448aa1857bdb.jpg", _BIO["teacher"]),
    (T("Al Jaber Mahmud", "আল জাবের মাহমুদ"), _ROLE["member"], _P + "2075096645638f685b2d9f0.jpg", _BIO["jaber"]),
    (T("Md. Nazmul Hoque", "মোঃ নাজমুল হক"), _ROLE["general"], _P + "310048748653df43110574.png", _BIO["private_shakti"]),
]

GOVERNANCE = {
    "title": T("Governance", "পরিচালনা পর্ষদ"),
    "intro": T("People's Welfare Foundation is overseen by a Governing Body, elected from its General Body.",
               "পিপলস ওয়েলফেয়ার ফাউন্ডেশন সাধারণ পর্ষদ থেকে নির্বাচিত একটি পরিচালনা পর্ষদের তত্ত্বাবধানে পরিচালিত হয়।"),
    "gb_title": T("Governing Body", "পরিচালনা পর্ষদ"),
    "gen_title": T("General Body", "সাধারণ পর্ষদ"),
    "read_more": T("Read profile", "প্রোফাইল পড়ুন"),
}

# ---------------------------------------------------------------------------
# Our team (all employees)
# ---------------------------------------------------------------------------
TEAM = {
    "title": T("Our team", "আমাদের টিম"),
    "intro": T("The staff who run our head office and branches. You can contact them directly.",
               "আমাদের প্রধান কার্যালয় ও শাখাগুলো পরিচালনাকারী কর্মীবৃন্দ। আপনি সরাসরি তাঁদের সাথে যোগাযোগ করতে পারেন।"),
    "people": [
        {"name": T("Md. Emdadul Hoque", "মোঃ এমদাদুল হক"),
         "role": T("Secretary & Executive Director", "সাধারণ সম্পাদক ও নির্বাহী পরিচালক"),
         "email": "hoque.emdad@gmail.com", "phones": ["01817293177"],
         "edu": T("Master's in Management, Chittagong University; MBA in Finance, Bangladesh University",
                  "ব্যবস্থাপনায় স্নাতকোত্তর, চট্টগ্রাম বিশ্ববিদ্যালয়; ফিন্যান্সে এমবিএ, বাংলাদেশ ইউনিভার্সিটি"),
         "image": _P + "1303072033660818f62057d.jpg"},
        {"name": T("Md. Iqbal Hossain", "মোঃ ইকবাল হোসেন"),
         "role": T("Finance Manager", "অর্থ ব্যবস্থাপক"),
         "email": "aiqbal.hossain@gmail.com", "phones": ["01677437429"],
         "edu": T("MBA", "এমবিএ"),
         "image": _P + "18931459661ca51da4433.jpg"},
        {"name": T("Md. Habibul Hoque", "মোঃ হাবিবুল হক"),
         "role": T("Program Manager", "প্রোগ্রাম ম্যানেজার"),
         "email": "habibulhoque24@gmail.com", "phones": ["01710945924"],
         "edu": T("M.Com", "এম.কম"),
         "image": _P + "808566635661ca5cad7945.jpg"},
        {"name": T("Md. Kamrul Hasan", "মোঃ কামরুল হাসান"),
         "role": T("MIS Officer", "এমআইএস অফিসার"),
         "email": "kamrulpwf@gmail.com", "phones": ["01718579126"],
         "edu": T("B.Sc. in Computer Science and Engineering, CCN University of Science & Technology; Diploma in Computer Science, Cumilla Polytechnic Institute",
                  "কম্পিউটার সায়েন্স অ্যান্ড ইঞ্জিনিয়ারিংয়ে বি.এসসি, সিসিএন ইউনিভার্সিটি অব সায়েন্স অ্যান্ড টেকনোলজি; কম্পিউটার সায়েন্সে ডিপ্লোমা, কুমিল্লা পলিটেকনিক ইনস্টিটিউট"),
         "image": _P + "1397552791661ca70e03b4e.JPG"},
        {"name": T("Md. Jahirul Hoque", "মোঃ জহিরুল হক"),
         "role": T("Branch Manager (Kaitra Branch)", "শাখা ব্যবস্থাপক (কৈত্রা শাখা)"),
         "email": "pwflaksam@gmail.com", "phones": ["01714249542", "01796568252"],
         "edu": T("BA", "বি.এ"),
         "image": _P + "1084806578661caad3d20bb.jpg"},
        {"name": T("Chandan Chandra Sutradar", "চন্দন চন্দ্র সূত্রধর"),
         "role": T("Branch Manager (Adda Branch)", "শাখা ব্যবস্থাপক (আড্ডা শাখা)"),
         "email": "pwfadda5@gmail.com", "phones": ["01814243853"],
         "edu": T("BA", "বি.এ"),
         "image": _P + "2033217244661cabad34ebb.jpg"},
        {"name": T("Md. Alauddin Mazumder", "মোঃ আলাউদ্দিন মজুমদার"),
         "role": T("Branch Manager (Bagmara Branch)", "শাখা ব্যবস্থাপক (বাগমারা শাখা)"),
         "email": "pwfbagmara@gmail.com", "phones": ["01796568253"],
         "edu": T("BBA", "বিবিএ"),
         "image": _P + "2369531416800ec53942ec.jpg"},
        {"name": T("Md. Aabdul Hashim", "মোঃ আব্দুল হাশিম"),
         "role": T("Branch Manager (Kaitra Branch)", "শাখা ব্যবস্থাপক (কৈত্রা শাখা)"),
         "email": "pwfkaitra@gmail.com", "phones": ["01796568251"],
         "edu": T("HSC", "এইচএসসি"),
         "image": _P + "624233266661cadafea8da.png"},
        {"name": T("Md. Saiful Islam", "মোঃ সাইফুল ইসলাম"),
         "role": T("Branch Manager", "শাখা ব্যবস্থাপক"),
         "email": "pwfkashinagar@gmail.com", "phones": ["01796568250"],
         "edu": T("MBA", "এমবিএ"),
         "image": _P + "6809839896800ec4360151.jpg"},
    ],
}

# ---------------------------------------------------------------------------
# Legal status
# ---------------------------------------------------------------------------
LEGAL = {
    "title": T("Legal status", "আইনগত অবস্থান"),
    "intro": T("People's Welfare Foundation is a registered society and is licensed by the Microcredit Regulatory Authority to run its microfinance program.",
               "পিপলস ওয়েলফেয়ার ফাউন্ডেশন একটি নিবন্ধিত সংস্থা এবং ক্ষুদ্রঋণ কার্যক্রম পরিচালনার জন্য মাইক্রোক্রেডিট রেগুলেটরি অথরিটির সনদপ্রাপ্ত।"),
    "certificates": [
        (T("Certificate of Registration of Societies", "সমিতি নিবন্ধন সনদ"), "pwf_admin_panel/img/sections/Licence/Jointstock.jpg"),
        (T("Microcredit Regulatory Authority licence", "মাইক্রোক্রেডিট রেগুলেটরি অথরিটির সনদ"), "pwf_admin_panel/img/sections/Licence/MRA.jpg"),
    ],
}

# ---------------------------------------------------------------------------
# Microfinance
# ---------------------------------------------------------------------------
MICROFINANCE = {
    "title": T("Microfinance", "ক্ষুদ্রঋণ"),
    "intro": T("Savings and loans for poor households in Cumilla, run through a group model since 2004.",
               "২০০৪ সাল থেকে দলভিত্তিক মডেলে কুমিল্লার দরিদ্র পরিবারের জন্য সঞ্চয় ও ঋণ সেবা।"),
    "image": "pwf_admin_panel/pwf_admin/images/main_slider/7322958946793afdc4e819.jpg",
    "image_alt": T("Loan disbursement launch at the Adda branch", "আড্ডা শাখার ঋণ বিতরণ শুভ উদ্বোধন"),
    "stats": [
        (T("99.53%", "৯৯.৫৩%"), T("realisation rate", "আদায়ের হার")),
        (T("197", "১৯৭"), T("village organisations", "গ্রাম সংগঠন")),
        (T("3,008", "৩,০০৮"), T("group members", "দলীয় সদস্য")),
        (T("2,172", "২,১৭২"), T("borrowers", "ঋণগ্রহীতা")),
    ],
    "pwf_title": T("Microfinance at People’s Welfare Foundation", "পিপলস ওয়েলফেয়ার ফাউন্ডেশনে ক্ষুদ্রঋণ"),
    "pwf": [
        T("The organisation's Microfinance Program (MFP) began in 2004. It has since been scaled up and linked with other projects to make financial services available to poor households, reduce their vulnerability and help them increase their income. The program focuses on raising the income of the rural poor by providing the financial support they need. Loans are disbursed mainly through the Jagoron, Agrosor and Agriculture loan products, among others.",
          "সংস্থার ক্ষুদ্রঋণ কর্মসূচি ২০০৪ সালে শুরু হয়। দরিদ্র পরিবারের কাছে আর্থিক সেবা পৌঁছে দেওয়া, তাদের ঝুঁকি কমানো এবং আয় বাড়াতে সহায়তা করার জন্য কর্মসূচিটি পরবর্তীতে সম্প্রসারিত হয়েছে এবং অন্যান্য প্রকল্পের সাথে যুক্ত হয়েছে। প্রয়োজনীয় আর্থিক সহায়তা দিয়ে গ্রামীণ দরিদ্র মানুষের আয় বৃদ্ধিই এর মূল লক্ষ্য। মূলত জাগরণ, অগ্রসর, কৃষি ঋণসহ বিভিন্ন ঋণ পণ্যের মাধ্যমে ঋণ বিতরণ করা হয়।"),
        T("The microfinance activity is designed to benefit the whole family, with particular emphasis on women and children. People's Welfare Foundation provides microcredit to its group members through a systematic process generally accepted in the country, with an effective monitoring system that keeps the activity on track and prevents problems caused by poor supervision or management. Repayments are collected weekly and monthly, and the realisation rate is 99.53%. The foundation gives group members a basic orientation so they understand the microfinance system and their role as borrowers. Demand for microfinance in our working area is very high.",
          "ক্ষুদ্রঋণ কার্যক্রমটি পুরো পরিবারের কল্যাণে, বিশেষ করে নারী ও শিশুদের কথা মাথায় রেখে সাজানো হয়েছে। দেশে সাধারণভাবে স্বীকৃত একটি পদ্ধতিগত প্রক্রিয়ায় পিপলস ওয়েলফেয়ার ফাউন্ডেশন দলীয় সদস্যদের ক্ষুদ্রঋণ দেয়। একটি কার্যকর তদারকি ব্যবস্থা কার্যক্রমকে সঠিক পথে রাখে, যাতে তত্ত্বাবধান বা ব্যবস্থাপনার ঘাটতিতে কোনো সমস্যা না হয়। কিস্তি আদায় হয় সাপ্তাহিক ও মাসিক ভিত্তিতে এবং আদায়ের হার ৯৯.৫৩%। ক্ষুদ্রঋণ ব্যবস্থা ও ঋণগ্রহীতা হিসেবে নিজেদের ভূমিকা বোঝাতে ফাউন্ডেশন সদস্যদের প্রাথমিক ধারণা দেয়। আমাদের কর্ম এলাকায় ক্ষুদ্রঋণের চাহিদা অনেক বেশি।"),
        T("The Microfinance Program is supported by People's Welfare Foundation's own fund, Palli Karma-Sahayak Foundation (PKSF), Mac Foundation, Bangladesh Commerce Bank Ltd., Mercantile Bank Ltd., Pubali Bank Ltd., Midas Financing Ltd. and locally borrowed funds.",
          "এই কর্মসূচিতে সহায়তা করছে পিপলস ওয়েলফেয়ার ফাউন্ডেশনের নিজস্ব তহবিল, পল্লী কর্ম-সহায়ক ফাউন্ডেশন (পিকেএসএফ), ম্যাক ফাউন্ডেশন, বাংলাদেশ কমার্স ব্যাংক লিমিটেড, মার্কেন্টাইল ব্যাংক লিমিটেড, পূবালী ব্যাংক লিমিটেড, মাইডাস ফাইন্যান্সিং লিমিটেড এবং স্থানীয় ঋণ তহবিল।"),
    ],
    "goal_title": T("Goal of the program", "কর্মসূচির লক্ষ্য"),
    "goal": T("The primary goal of the Microfinance Program is to promote sustainable socio-economic development for people with low incomes, landless people and disadvantaged people, so that good planning, implementation and proper use of resources help them achieve a dignified livelihood in their families and in society.",
              "ক্ষুদ্রঋণ কর্মসূচির প্রধান লক্ষ্য হলো স্বল্প আয়ের, ভূমিহীন ও সুবিধাবঞ্চিত মানুষের টেকসই আর্থ-সামাজিক উন্নয়ন, যাতে সঠিক পরিকল্পনা, বাস্তবায়ন ও সম্পদের যথাযথ ব্যবহারের মাধ্যমে তারা পরিবার ও সমাজে মর্যাদাপূর্ণ জীবিকা অর্জন করতে পারে।"),
    "objectives_title": T("Objectives", "উদ্দেশ্য"),
    "objectives": [
        T("To organise women's groups for empowerment", "ক্ষমতায়নের জন্য নারী দল গঠন করা"),
        T("To build the financial strength of disadvantaged people in rural areas and slums", "গ্রাম ও বস্তির সুবিধাবঞ্চিত মানুষের আর্থিক সক্ষমতা বৃদ্ধি করা"),
        T("To develop leadership skills and core management competencies", "নেতৃত্বের দক্ষতা ও ব্যবস্থাপনার মূল সক্ষমতা গড়ে তোলা"),
        T("To improve gender equality and the human rights situation", "জেন্ডার সমতা ও মানবাধিকার পরিস্থিতির উন্নয়ন করা"),
        T("To improve child development (establishing child rights in the family through microcredit, entrepreneurship and awareness)", "শিশুর বিকাশ নিশ্চিত করা (ক্ষুদ্রঋণ, উদ্যোক্তা উন্নয়ন ও সচেতনতার মাধ্যমে পরিবারে শিশু অধিকার প্রতিষ্ঠা)"),
        T("To build awareness, group management, leadership and skills for income-generating activities (IGAs)", "আয়বর্ধক কার্যক্রমের জন্য সচেতনতা, দল ব্যবস্থাপনা, নেতৃত্ব ও দক্ষতা উন্নয়ন করা"),
        T("To establish an ecologically balanced environment", "পরিবেশগত ভারসাম্যপূর্ণ পরিবেশ প্রতিষ্ঠা করা"),
    ],
    "areas_title": T("Areas of the Microfinance Program", "ক্ষুদ্রঋণ কর্মসূচির এলাকা"),
    "areas_head": [T("#", "#"), T("Branch", "শাখা"), T("District", "জেলা"), T("Upazilas", "উপজেলা"),
                   T("Unions covered", "আওতাভুক্ত ইউনিয়ন"), T("Villages covered", "আওতাভুক্ত গ্রাম"), T("Staff", "কর্মী")],
    "areas": [
        [T("1", "১"), T("Kaitra (with Head Office)", "কৈত্রা (প্রধান কার্যালয়সহ)"), T("Cumilla", "কুমিল্লা"), T("Laksam, Barura and Lalmai", "লাকসাম, বরুড়া ও লালমাই"), T("8", "৮"), T("32", "৩২"), T("10", "১০")],
        [T("2", "২"), T("Laksam", "লাকসাম"), T("Cumilla", "কুমিল্লা"), T("Laksam and Lalmai", "লাকসাম ও লালমাই"), T("8", "৮"), T("30", "৩০"), T("5", "৫")],
        [T("3", "৩"), T("Bagmara", "বাগমারা"), T("Cumilla", "কুমিল্লা"), T("Lalmai, Cumilla Sadar South and Laksam", "লালমাই, কুমিল্লা সদর দক্ষিণ ও লাকসাম"), T("9", "৯"), T("43", "৪৩"), T("6", "৬")],
        [T("4", "৪"), T("Kashinagar", "কাশিনগর"), T("Cumilla", "কুমিল্লা"), T("Chauddagram, Lalmai and Cumilla Sadar", "চৌদ্দগ্রাম, লালমাই ও কুমিল্লা সদর"), T("6", "৬"), T("33", "৩৩"), T("4", "৪")],
    ],
    "areas_total": [T("Total", "মোট"), T("31", "৩১"), T("138", "১৩৮"), T("25", "২৫")],
    "activities_title": T("Activities", "কার্যক্রম"),
    "activities": [
        (T("Institution building at the grassroots level", "তৃণমূল পর্যায়ে প্রতিষ্ঠান গঠন"),
         T("Group formation is carried out in Cumilla District. People’s Welfare Foundation actively forms and nurtures village-level groups, particularly among the poorer sections of the community. The groups are made up of poor women in the target villages, each with 10–30 members. People’s Welfare Foundation has 197 village organisations with 3,008 members, of whom 2,172 are borrowers.",
           "কুমিল্লা জেলায় দল গঠন কার্যক্রম পরিচালিত হচ্ছে। পিপলস ওয়েলফেয়ার ফাউন্ডেশন বিশেষ করে সমাজের দরিদ্র অংশের মধ্যে গ্রামভিত্তিক দল গঠন ও লালনে সক্রিয়ভাবে কাজ করছে। লক্ষ্যভুক্ত গ্রামের দরিদ্র নারীরা এসব দলের সদস্য; প্রতিটি দলে ১০–৩০ জন সদস্য থাকেন। ফাউন্ডেশনের ১৯৭টি গ্রাম সংগঠনে ৩,০০৮ জন সদস্য রয়েছেন, যাদের মধ্যে ২,১৭২ জন ঋণগ্রহীতা।")),
        (T("Weekly village group meeting", "সাপ্তাহিক গ্রাম দলীয় সভা"),
         T("The weekly group meeting is an essential tool for organising, mobilising and raising awareness among poor people, and it carries forward all development activities. It is the focal point of decision-making on every development issue, including microfinance. Our microfinance follows a group model: members form groups of five, and about six groups form a centre. A Community Organiser holds village organisation (VO) meetings every week. Membership increased by 512 from FY 2022–2023 to FY 2023–2024, due to some inactivity issues.",
           "দরিদ্র মানুষকে সংগঠিত, উদ্বুদ্ধ ও সচেতন করার জন্য সাপ্তাহিক দলীয় সভা একটি অপরিহার্য মাধ্যম, যা সকল উন্নয়ন কার্যক্রম এগিয়ে নিতে সহায়ক। ক্ষুদ্রঋণসহ সব উন্নয়ন বিষয়ে সিদ্ধান্ত গ্রহণের কেন্দ্রবিন্দু এই সভা। আমাদের ক্ষুদ্রঋণ একটি দলভিত্তিক মডেলে পরিচালিত হয়: পাঁচজন সদস্য নিয়ে একটি দল এবং প্রায় ছয়টি দল নিয়ে একটি কেন্দ্র গঠিত হয়। কমিউনিটি অর্গানাইজার প্রতি সপ্তাহে গ্রাম সংগঠনের সভা পরিচালনা করেন। কিছু নিষ্ক্রিয়তার কারণে ২০২২–২০২৩ থেকে ২০২৩–২০২৪ অর্থবছরে সদস্য সংখ্যা ৫১২ জন বৃদ্ধি পেয়েছে।")),
    ],
    "charts_title": T("Program charts", "কর্মসূচির চার্ট"),
    "charts": ["upload/216757554.png", "upload/1720428210.png", "upload/1090419323.png", "upload/1922234790.png",
               "upload/1079960292.png", "upload/669891667.png", "upload/3069345.png"],
    "context_title": T("Microcredit in Bangladesh", "বাংলাদেশে ক্ষুদ্রঋণ"),
    "context": [
        T("Any agency that the Government does not control can be regarded as an NGO. The public perception of non-governmental organisations (NGOs) is that they work for the common good of individuals or groups. The history of NGOs in Bangladesh can be traced back to the British colonial period, when NGOs in their traditional form worked as religious trust-based schools, hospitals and orphanages. NGOs in Bangladesh were radically transformed into development agents after independence, and since the 1970s they have been part of the country's institutional poverty alleviation framework. The NGO sector is an inseparable part of our society. Gradually NGOs began working in group formation, credit, formal and non-formal education, health and nutrition, family planning and mother and child health (MCH), gender development, poultry and livestock, agriculture, sanitation, environment, human rights, advocacy, legal aid and many other fields. Untiring effort and intrinsic zeal have led NGOs to help the poor alleviate poverty and to empower them in every aspect of social life.",
          "সরকারের নিয়ন্ত্রণের বাইরে থাকা যেকোনো সংস্থাকে এনজিও বলা যায়। সাধারণ মানুষের ধারণা, বেসরকারি সংস্থা (এনজিও) ব্যক্তি বা গোষ্ঠীর কল্যাণে কাজ করে। বাংলাদেশে এনজিওর ইতিহাস ব্রিটিশ ঔপনিবেশিক আমল পর্যন্ত বিস্তৃত; সে সময় এনজিওগুলো প্রথাগতভাবে ধর্মীয় ট্রাস্টভিত্তিক বিদ্যালয়, হাসপাতাল ও এতিমখানা হিসেবে কাজ করত। স্বাধীনতার পর বাংলাদেশের এনজিওগুলো আমূল পরিবর্তিত হয়ে উন্নয়ন সংস্থায় রূপ নেয় এবং ১৯৭০-এর দশক থেকে দেশের প্রাতিষ্ঠানিক দারিদ্র্য বিমোচন কাঠামোর অংশ হয়ে ওঠে। এনজিও খাত আমাদের সমাজের অবিচ্ছেদ্য অংশ। ধীরে ধীরে এনজিওগুলো দল গঠন, ঋণ, আনুষ্ঠানিক ও উপানুষ্ঠানিক শিক্ষা, স্বাস্থ্য ও পুষ্টি, পরিবার পরিকল্পনা ও মা-শিশু স্বাস্থ্য, জেন্ডার উন্নয়ন, হাঁস-মুরগি ও প্রাণিসম্পদ, কৃষি, স্যানিটেশন, পরিবেশ, মানবাধিকার, অ্যাডভোকেসি, আইনি সহায়তাসহ নানা ক্ষেত্রে কাজ শুরু করে। অক্লান্ত প্রচেষ্টা ও আন্তরিকতার মাধ্যমে এনজিওগুলো দরিদ্র মানুষকে দারিদ্র্য বিমোচনে সহায়তা করছে এবং সামাজিক জীবনের সব ক্ষেত্রে তাদের ক্ষমতায়ন করছে।"),
        T("Various statutory and administrative regulations govern NGO registration, prior review, project approval and the use of foreign funds in Bangladesh. The legal framework has two main dimensions: laws that incorporate NGOs and give them legal status, and laws that govern their relationship with the Government. NGOs in Bangladesh are registered under different Acts: (1) the Societies Registration Act, 1860; (2) the Trust Act, 1882; (3) the Voluntary Social Welfare Agencies (Regulation and Control) Ordinance, 1961; (4) the Co-operative Societies Act, 1925; and (5) the Companies Act, 1913 (amended in 1914). NGOs registered under these acts are controlled by (1) the Voluntary Social Welfare Agencies (Regulation and Control) Ordinance, 1961; (2) the Foreign Donation (Voluntary Activities) Regulation Ordinance, 1978 (amended in 1982); and (3) the Foreign Contribution (Regulation) Ordinance, 1982. Most NGOs are registered under the Societies Registration Act. The NGO Affairs Bureau (NGOAB) was established in 1990 with the authority to register and regulate all NGOs operating with foreign funds in Bangladesh. The many laws, ordinances, rules and regulations have produced difficulties and inconsistencies; the whole legal framework needs to be revamped to promote a healthy NGO sector and to strengthen government–NGO collaboration and partnership for the betterment of the people.",
          "বাংলাদেশে এনজিওর নিবন্ধন, পূর্ব-পর্যালোচনা, প্রকল্প অনুমোদন ও বৈদেশিক অনুদান ব্যবহারের জন্য বিভিন্ন আইনগত ও প্রশাসনিক বিধান রয়েছে। এই আইনি কাঠামোর দুটি প্রধান দিক: একটি হলো এনজিওকে আইনি সত্তা প্রদানের আইন, অন্যটি সরকারের সাথে এনজিওর সম্পর্ক নিয়ন্ত্রণের আইন। বাংলাদেশে এনজিওগুলো বিভিন্ন আইনে নিবন্ধিত হয়: (১) সোসাইটিজ রেজিস্ট্রেশন অ্যাক্ট, ১৮৬০; (২) ট্রাস্ট অ্যাক্ট, ১৮৮২; (৩) স্বেচ্ছাসেবী সমাজকল্যাণ সংস্থা (নিবন্ধন ও নিয়ন্ত্রণ) অধ্যাদেশ, ১৯৬১; (৪) সমবায় সমিতি আইন, ১৯২৫; এবং (৫) কোম্পানি আইন, ১৯১৩ (১৯১৪ সালে সংশোধিত)। এসব আইনে নিবন্ধিত এনজিও নিয়ন্ত্রিত হয় (১) স্বেচ্ছাসেবী সমাজকল্যাণ সংস্থা (নিবন্ধন ও নিয়ন্ত্রণ) অধ্যাদেশ, ১৯৬১; (২) বৈদেশিক অনুদান (স্বেচ্ছাসেবী কার্যক্রম) নিয়ন্ত্রণ অধ্যাদেশ, ১৯৭৮ (১৯৮২ সালে সংশোধিত); এবং (৩) বৈদেশিক অনুদান (নিয়ন্ত্রণ) অধ্যাদেশ, ১৯৮২ দ্বারা। সবচেয়ে বেশি এনজিও নিবন্ধিত হয়েছে সোসাইটিজ রেজিস্ট্রেশন অ্যাক্টের অধীনে। বৈদেশিক অনুদানে পরিচালিত সকল এনজিওর নিবন্ধন ও নিয়ন্ত্রণের ক্ষমতা দিয়ে ১৯৯০ সালে এনজিও বিষয়ক ব্যুরো প্রতিষ্ঠিত হয়। বহুসংখ্যক আইন, অধ্যাদেশ, বিধি ও প্রবিধানের কারণে নানা জটিলতা ও অসংগতি দেখা দিয়েছে। একটি সুস্থ এনজিও খাত গড়ে তুলতে এবং জনগণের কল্যাণে সরকার-এনজিও সহযোগিতা ও অংশীদারিত্ব জোরদার করতে পুরো আইনি কাঠামো ঢেলে সাজানো প্রয়োজন।"),
        T("In Bangladesh, the Microcredit Regulatory Authority (MRA) is the sole regulator of the microfinance sector, except for banks and some government bodies that follow their own regulatory frameworks. The sector includes MRA-licensed microfinance institutions (MFIs), Grameen Bank, commercial banks and various government agencies. In fiscal year 2023–2024 these institutions together served 69.35 million people with credit, deposits and many social development services. These services are vital for nurturing micro-entrepreneurship, developing human resources and creating jobs, and they have contributed greatly to financial inclusion, reaching 42.05% of the total population. While MRA-licensed MFIs dominate the sector, the contributions of other organisations remain significant.",
          "বাংলাদেশে ক্ষুদ্রঋণ খাতের একমাত্র নিয়ন্ত্রক সংস্থা মাইক্রোক্রেডিট রেগুলেটরি অথরিটি (এমআরএ); তবে ব্যাংক ও কিছু সরকারি প্রতিষ্ঠান নিজস্ব নিয়ন্ত্রণ কাঠামো অনুসরণ করে। এই খাতে রয়েছে এমআরএ-লাইসেন্সপ্রাপ্ত ক্ষুদ্রঋণ প্রতিষ্ঠান, গ্রামীণ ব্যাংক, বাণিজ্যিক ব্যাংক ও বিভিন্ন সরকারি সংস্থা। ২০২৩–২০২৪ অর্থবছরে এসব প্রতিষ্ঠান মিলে ৬ কোটি ৯৩ লাখ ৫০ হাজার মানুষকে ঋণ, সঞ্চয় ও নানা সামাজিক উন্নয়ন সেবা দিয়েছে। ক্ষুদ্র উদ্যোক্তা তৈরি, মানবসম্পদ উন্নয়ন ও কর্মসংস্থান সৃষ্টিতে এই সেবা অপরিহার্য, এবং মোট জনসংখ্যার ৪২.০৫% মানুষের কাছে পৌঁছে দেশের আর্থিক অন্তর্ভুক্তিতে উল্লেখযোগ্য অবদান রেখেছে। এমআরএ-লাইসেন্সপ্রাপ্ত প্রতিষ্ঠানগুলো এই খাতে প্রধান ভূমিকা রাখলেও অন্যান্য প্রতিষ্ঠানের অবদানও উল্লেখযোগ্য।"),
        T("MRA-licensed MFIs: as of 30 June 2024, the MRA had issued 882 licences to qualified MFIs and cancelled 151 for non-compliance. The 731 MFIs under the MRA's jurisdiction provide microcredit services to 40.86 million people. On the same date their loans outstanding reached BDT 1,504.20 billion, cumulative disbursement BDT 2,493.02 billion, and total savings BDT 620.55 billion. This wide presence shows the commitment of MRA-licensed MFIs to financial inclusion and to empowering people, especially in underserved communities, with access to essential financial services.",
          "এমআরএ-লাইসেন্সপ্রাপ্ত ক্ষুদ্রঋণ প্রতিষ্ঠান: ৩০ জুন ২০২৪ পর্যন্ত এমআরএ যোগ্য প্রতিষ্ঠানগুলোকে ৮৮২টি লাইসেন্স দিয়েছে এবং শর্ত পালন না করায় ১৫১টি বাতিল করেছে। এমআরএ-র আওতায় ৭৩১টি প্রতিষ্ঠান ৪ কোটি ৮ লাখ ৬০ হাজার মানুষকে ক্ষুদ্রঋণ সেবা দিচ্ছে। একই তারিখে এদের ঋণ স্থিতি ১,৫০৪.২০ বিলিয়ন টাকা, মোট ঋণ বিতরণ ২,৪৯৩.০২ বিলিয়ন টাকা এবং মোট সঞ্চয় ৬২০.৫৫ বিলিয়ন টাকা। এই বিস্তৃত উপস্থিতি আর্থিক অন্তর্ভুক্তি এবং বিশেষ করে সুবিধাবঞ্চিত জনগোষ্ঠীকে প্রয়োজনীয় আর্থিক সেবা দিয়ে ক্ষমতায়নে এমআরএ-লাইসেন্সপ্রাপ্ত প্রতিষ্ঠানগুলোর অঙ্গীকারের প্রমাণ।"),
    ],
}

# ---------------------------------------------------------------------------
# Education
# ---------------------------------------------------------------------------
EDUCATION = {
    "title": T("Education", "শিক্ষা"),
    "intro": T("Free, non-formal pre-primary schools in Nangalkot, run in partnership with BRAC.",
               "ব্র্যাকের অংশীদারিত্বে নাঙ্গলকোটে বিনামূল্যের উপানুষ্ঠানিক প্রাক-প্রাথমিক বিদ্যালয়।"),
    "stats": [
        (T("16", "১৬"), T("pre-primary schools", "প্রাক-প্রাথমিক বিদ্যালয়")),
        (T("512+", "৫১২+"), T("students", "শিক্ষার্থী")),
        (T("16", "১৬"), T("teachers from the community", "স্থানীয় শিক্ষক")),
    ],
    "paragraphs": [
        T("People’s Welfare Foundation, in partnership with BRAC, runs non-formal pre-primary education in Nangalkot Upazila, Cumilla District. The program operates sixteen pre-primary schools with over 512 students in a hard-to-reach part of the upazila. The schools were created to reach the 40% of school-age children not enrolled in government schools. Some children lived too far to walk to existing schools; others had dropped out or never enrolled and were now too old to enter the formal system.",
          "পিপলস ওয়েলফেয়ার ফাউন্ডেশন ব্র্যাকের সাথে অংশীদারিত্বে কুমিল্লা জেলার নাঙ্গলকোট উপজেলায় উপানুষ্ঠানিক প্রাক-প্রাথমিক শিক্ষা কার্যক্রম পরিচালনা করে। উপজেলার একটি দুর্গম এলাকায় ১৬টি প্রাক-প্রাথমিক বিদ্যালয়ে ৫১২ জনের বেশি শিক্ষার্থী পড়াশোনা করছে। সরকারি বিদ্যালয়ে ভর্তি না হওয়া ৪০% স্কুলগামী বয়সী শিশুর কাছে পৌঁছাতে এই বিদ্যালয়গুলো গড়ে তোলা হয়েছে। কিছু শিশু বিদ্যমান বিদ্যালয় থেকে এত দূরে থাকত যে হেঁটে যাওয়া সম্ভব ছিল না; অন্যরা ঝরে পড়েছিল বা কখনো ভর্তি হয়নি এবং আনুষ্ঠানিক শিক্ষায় প্রবেশের বয়স পেরিয়ে গিয়েছিল।"),
        T("The core components of the BRAC school model are that it is free for all, the teacher is a woman from the community, the hours of instruction are flexible and set by the community, and the curriculum is engaging, with many songs and physical exercise. The schools accept only poor students and usually enrol more girls than boys. Alongside standard subjects, the curriculum includes life skills, touching on health and social issues such as early marriage, and human rights. The school buildings are structurally simple. There is no homework, because the children do not have time to complete it and their parents are often unable to help.",
          "ব্র্যাক স্কুল মডেলের মূল বৈশিষ্ট্য হলো: এটি সবার জন্য বিনামূল্যে, শিক্ষক স্থানীয় জনগোষ্ঠীর একজন নারী, পাঠদানের সময় নমনীয় ও স্থানীয়ভাবে নির্ধারিত, এবং পাঠ্যক্রম আকর্ষণীয় — অনেক গান ও শারীরিক ব্যায়ামসহ। বিদ্যালয়গুলো কেবল দরিদ্র শিক্ষার্থী ভর্তি করে এবং সাধারণত ছেলেদের চেয়ে মেয়েদের সংখ্যা বেশি থাকে। নিয়মিত বিষয়ের পাশাপাশি পাঠ্যক্রমে রয়েছে জীবন দক্ষতা, স্বাস্থ্য ও বাল্যবিবাহের মতো সামাজিক বিষয় এবং মানবাধিকার। বিদ্যালয় ভবনগুলো সাধারণ কাঠামোর। কোনো বাড়ির কাজ দেওয়া হয় না, কারণ শিশুদের তা করার সময় থাকে না এবং অভিভাবকেরাও প্রায়ই সাহায্য করতে পারেন না।"),
        T("Teachers are closely supported and monitored, with regular visits from program organisers and monthly training. People’s Welfare Foundation helps parent committees understand and value their children's education and keep the schools accountable to the community.",
          "শিক্ষকদের নিবিড়ভাবে সহায়তা ও তদারকি করা হয়; প্রোগ্রাম অর্গানাইজাররা নিয়মিত পরিদর্শন করেন এবং মাসিক প্রশিক্ষণ দেওয়া হয়। অভিভাবক কমিটিগুলো যাতে সন্তানদের শিক্ষার মূল্য বোঝে এবং বিদ্যালয়কে জনগোষ্ঠীর কাছে জবাবদিহিমূলক রাখে, সে জন্য পিপলস ওয়েলফেয়ার ফাউন্ডেশন তাদের সহায়তা করে।"),
    ],
    "images": ["upload/812902664.jpg", "upload/1040602478.jpg"],
    "image_alt": T("Pre-primary school", "প্রাক-প্রাথমিক বিদ্যালয়"),
}

# ---------------------------------------------------------------------------
# Water & sanitation
# ---------------------------------------------------------------------------
WATER = {
    "title": T("Water & sanitation", "পানি ও স্যানিটেশন"),
    "intro": T("Safe drinking water and full sanitation coverage for Kaitra village.",
               "কৈত্রা গ্রামে নিরাপদ খাবার পানি ও শতভাগ স্যানিটেশন।"),
    "stats": [
        (T("295", "২৯৫"), T("families with sanitary latrines", "পরিবারে স্যানিটারি ল্যাট্রিন")),
        (T("100%", "১০০%"), T("sanitation coverage in Kaitra", "কৈত্রায় স্যানিটেশন কভারেজ")),
        (T("30", "৩০"), T("tube wells installed", "নলকূপ স্থাপন")),
        (T("400+", "৪০০+"), T("families with arsenic-free water", "পরিবার আর্সেনিকমুক্ত পানি পাচ্ছে")),
    ],
    "paragraphs": [
        T("The Foundation donated 295 sets of sanitary equipment to 295 families in Kaitra village and made them aware of how to use sanitary latrines. The village now has 100 percent sanitation coverage.",
          "ফাউন্ডেশন কৈত্রা গ্রামের ২৯৫টি পরিবারকে ২৯৫ সেট স্যানিটারি সামগ্রী দিয়েছে এবং স্যানিটারি ল্যাট্রিন ব্যবহারে সচেতন করেছে। ফলে গ্রামটি এখন শতভাগ স্যানিটেশনের আওতায়।"),
        T("We contributed and installed 30 tube wells for safe drinking water, and more than 400 families now use safe, pure, arsenic-free water.",
          "বিশুদ্ধ খাবার পানির জন্য আমরা ৩০টি নলকূপ দিয়েছি ও স্থাপন করেছি; এখন ৪০০-এর বেশি পরিবার নিরাপদ, বিশুদ্ধ ও আর্সেনিকমুক্ত পানি ব্যবহার করছে।"),
    ],
    "images": ["upload/947407651.jpg", "upload/35724395.jpg", "upload/1389982899.jpg"],
    "image_alt": T("Water and sanitation work", "পানি ও স্যানিটেশন কার্যক্রম"),
}

# ---------------------------------------------------------------------------
# Completed programmes
# ---------------------------------------------------------------------------
COMPLETED = {
    "title": T("Completed programmes", "সম্পন্ন কর্মসূচি"),
    "intro": T("Projects we have finished, many of them funded by Bangladesh NGO Foundation.",
               "আমাদের সম্পন্ন প্রকল্পসমূহ, যার অনেকগুলোর অর্থায়ন করেছে বাংলাদেশ এনজিও ফাউন্ডেশন।"),
    "items": [
        (T("Safe drinking water", "নিরাপদ খাবার পানি"),
         T("We contributed and installed 30 tube wells for safe drinking water, and more than 400 families now use safe, pure, arsenic-free water.",
           "বিশুদ্ধ খাবার পানির জন্য আমরা ৩০টি নলকূপ দিয়েছি ও স্থাপন করেছি; এখন ৪০০-এর বেশি পরিবার নিরাপদ, বিশুদ্ধ ও আর্সেনিকমুক্ত পানি ব্যবহার করছে।"), "water"),
        (T("Sewing training", "সেলাই প্রশিক্ষণ"),
         T("Sewing training and 80 sewing machines brought a tremendous change in income for 80 families, who now work as skilled workers.",
           "সেলাই প্রশিক্ষণ ও ৮০টি সেলাই মেশিন প্রদানের ফলে ৮০টি পরিবারের আয়ে ব্যাপক পরিবর্তন এসেছে; তারা এখন দক্ষ কর্মী হিসেবে কাজ করছে।"), "sewing"),
        (T("Wheelchairs", "হুইলচেয়ার"),
         T("We contributed ten wheelchairs to disabled people in ten families.",
           "দশটি পরিবারের প্রতিবন্ধী সদস্যদের জন্য আমরা দশটি হুইলচেয়ার দিয়েছি।"), "wheelchair"),
        (T("Disability assessment", "প্রতিবন্ধিতা মূল্যায়ন"),
         T("With the Upazila Social Welfare Office, Laksam, we took part in identifying people with disabilities and assessing the range of disability in Laksam Purba union, where 245 people were assessed.",
           "লাকসাম উপজেলা সমাজসেবা অফিসের সাথে আমরা লাকসাম পূর্ব ইউনিয়নে প্রতিবন্ধী ব্যক্তিদের শনাক্তকরণ ও প্রতিবন্ধিতার মাত্রা নিরূপণে অংশ নিয়েছি; সেখানে ২৪৫ জনের মূল্যায়ন করা হয়েছে।"), "wheelchair"),
        (T("Goat rearing", "ছাগল পালন"),
         T("We distributed 50 goats among 50 disadvantaged women in the villages, with training on goat rearing, giving them hope in their struggle to make a living.",
           "গ্রামের ৫০ জন সুবিধাবঞ্চিত নারীকে ছাগল পালনের প্রশিক্ষণসহ ৫০টি ছাগল বিতরণ করা হয়েছে, যা জীবিকার সংগ্রামে তাদের আশাবাদী করে তুলেছে।"), "goat"),
        (T("Tree planting", "বৃক্ষরোপণ"),
         T("We distributed 6,500 tree saplings among 1,500 families in the area, and provided training.",
           "এলাকার ১,৫০০টি পরিবারে ৬,৫০০টি গাছের চারা বিতরণ করা হয়েছে এবং প্রশিক্ষণ দেওয়া হয়েছে।"), "tree"),
    ],
    "images": ["upload/298753408.jpg", "upload/1099409889.jpg"],
    "image_alt": T("Completed programme", "সম্পন্ন কর্মসূচি"),
}

# ---------------------------------------------------------------------------
# Transparency: reports and documents (newest first)
# ---------------------------------------------------------------------------
_D = "pwf_admin_panel/pwf_admin/assests/images/stock/"
REPORTS = {
    "title": T("Transparency & reports", "স্বচ্ছতা ও প্রতিবেদন"),
    "intro": T("Our annual reports, audits, credit ratings, policies and governing documents. Every document opens as a PDF.",
               "আমাদের বার্ষিক প্রতিবেদন, অডিট, ক্রেডিট রেটিং, নীতিমালা ও পরিচালনা সংক্রান্ত নথি। প্রতিটি নথি পিডিএফ আকারে খুলবে।"),
    "sections": [
        {"id": "annual", "title": T("Annual reports", "বার্ষিক প্রতিবেদন"), "docs": [
            (T("Annual Report, June 2024", "বার্ষিক প্রতিবেদন, জুন ২০২৪"), _D + "17636974486757f7274bc66.pdf", "annual-report-2024.pdf"),
            (T("Annual Report, June 2023", "বার্ষিক প্রতিবেদন, জুন ২০২৩"), _D + "139587687265a5d782e4e3a.pdf", "annual-report-2023.pdf"),
            (T("Annual Report, June 2022", "বার্ষিক প্রতিবেদন, জুন ২০২২"), _D + "123246060263b02fed3f618.pdf", "annual-report-2022.pdf"),
            (T("Annual Report, June 2021", "বার্ষিক প্রতিবেদন, জুন ২০২১"), _D + "1363646457629a1a824c1f1.pdf", "annual-report-2021.pdf"),
            (T("Annual Report, June 2020", "বার্ষিক প্রতিবেদন, জুন ২০২০"), _D + "1828487489629a19fa9de04.pdf", "annual-report-2020.pdf"),
            (T("Annual Report, June 2019", "বার্ষিক প্রতিবেদন, জুন ২০১৯"), _D + "13671808825f926b3751265.pdf", "annual-report-2019.pdf"),
            (T("Annual Report, June 2018", "বার্ষিক প্রতিবেদন, জুন ২০১৮"), _D + "4136685365c6e342f5682e.pdf", "annual-report-2018.pdf"),
            (T("Annual Report, June 2017", "বার্ষিক প্রতিবেদন, জুন ২০১৭"), _D + "19583674685c6e354b77cfe.pdf", "annual-report-2017.pdf"),
        ]},
        {"id": "audit", "title": T("Audit reports", "অডিট প্রতিবেদন"), "docs": [
            (T("Audit Report 2023–2024", "অডিট প্রতিবেদন ২০২৩–২০২৪"), _D + "710162576715d86b09642.pdf", "audit-report-2023-2024.pdf"),
            (T("Audit Report 2022–2023", "অডিট প্রতিবেদন ২০২২–২০২৩"), _D + "1941604278651a588c16b61.pdf", "audit-report-2022-2023.pdf"),
            (T("Audit Report, June 2022", "অডিট প্রতিবেদন, জুন ২০২২"), _D + "14328873226317116e7b061.pdf", "audit-report-2022.pdf"),
            (T("Audit Report, June 2021", "অডিট প্রতিবেদন, জুন ২০২১"), _D + "Audit_Report_June_2021.pdf", "audit-report-2021.pdf"),
            (T("Audit Report, June 2020", "অডিট প্রতিবেদন, জুন ২০২০"), _D + "11920499585fbc9111995b0.pdf", "audit-report-2020.pdf"),
            (T("Audit Report, June 2019", "অডিট প্রতিবেদন, জুন ২০১৯"), _D + "4632596555d9c0ddc42f3e.pdf", "audit-report-2019.pdf"),
            (T("Audit Report, June 2018", "অডিট প্রতিবেদন, জুন ২০১৮"), _D + "12715582665c94ef637141c.pdf", "audit-report-2018.pdf"),
        ]},
        {"id": "credit-rating", "title": T("Credit rating", "ক্রেডিট রেটিং"), "docs": [
            (T("Credit Rating 2024", "ক্রেডিট রেটিং ২০২৪"), _D + "2108208772661c9c6498f5b.pdf", "credit-rating-2024.pdf"),
            (T("Credit Rating 2022–2023", "ক্রেডিট রেটিং ২০২২–২০২৩"), _D + "125923965263cf83803f028.pdf", "credit-rating-2022-2023.pdf"),
            (T("Credit Rating 2021–2022", "ক্রেডিট রেটিং ২০২১–২০২২"), _D + "Credit_Rating_2021-2022.pdf", "credit-rating-2021-2022.pdf"),
            (T("Credit Rating 2020–2021", "ক্রেডিট রেটিং ২০২০–২০২১"), _D + "20606458735fbc92750ad1f.pdf", "credit-rating-2020-2021.pdf"),
        ]},
        {"id": "policies", "title": T("Manuals & policies", "ম্যানুয়াল ও নীতিমালা"), "docs": [
            (T("Procurement Policy, September 2023", "ক্রয় নীতিমালা, সেপ্টেম্বর ২০২৩"), _D + "1540514164ff093613e4d.pdf", "procurement-policy-2023.pdf"),
            (T("Integrity Policy, September 2023", "শুদ্ধাচার নীতিমালা, সেপ্টেম্বর ২০২৩"), _D + "27504770064ff0b2d162de.pdf", "integrity-policy-2023.pdf"),
            (T("Microfinance Manual, July 2023", "ক্ষুদ্রঋণ ম্যানুয়াল, জুলাই ২০২৩"), _D + "3019985964ff01f8d6793.pdf", "microfinance-manual-2023.pdf"),
            (T("Apadkalin (Emergency) Policy, July 2023", "আপদকালীন নীতিমালা, জুলাই ২০২৩"), _D + "15725944364ff0c0fd549a.pdf", "apadkalin-policy-2023.pdf"),
            (T("Gender Policy, January 2023", "জেন্ডার নীতিমালা, জানুয়ারি ২০২৩"), _D + "20324505564ff026d3362f.pdf", "gender-policy-2023.pdf"),
            (T("Service Rules and Administrative Policy, July 2021", "চাকরি বিধিমালা ও প্রশাসনিক নীতিমালা, জুলাই ২০২১"), _D + "207679195564ff0cad10d70.pdf", "service-rules-2021.pdf"),
            (T("Financial Policy, April 2020", "আর্থিক নীতিমালা, এপ্রিল ২০২০"), _D + "4710387364ff0cf64f45d.pdf", "financial-policy-2020.pdf"),
            (T("Gbanker User Manual", "জিব্যাংকার ব্যবহার নির্দেশিকা"), _D + "111573159565e6e56a23ecb.pdf", "gbanker-user-manual.pdf"),
        ]},
        {"id": "memorandum", "title": T("Memorandum & rules", "স্মারকলিপি ও বিধিমালা"), "docs": [
            (T("Memorandum of Association and Rules & Regulations", "সংঘস্মারক ও বিধিমালা"), _D + "204876446964ff09d7c32d0.pdf", "memorandum-and-rules.pdf"),
        ]},
    ],
    "legal_link": T("Registration certificates are on the Legal status page.", "নিবন্ধন সনদসমূহ আইনগত অবস্থান পাতায় রয়েছে।"),
}

# ---------------------------------------------------------------------------
# News and notices
# ---------------------------------------------------------------------------
NEWS = {
    "title": T("News & notices", "খবর ও বিজ্ঞপ্তি"),
    "intro": T("Updates from People's Welfare Foundation, and official notices for members.",
               "পিপলস ওয়েলফেয়ার ফাউন্ডেশনের হালনাগাদ খবর এবং সদস্যদের জন্য দাপ্তরিক বিজ্ঞপ্তি।"),
    "news_title": T("News & events", "খবর ও অনুষ্ঠান"),
    "notices_title": T("Notices & circulars", "বিজ্ঞপ্তি ও সার্কুলার"),
    # (date ISO, date label, title, text, place, image or None)
    "items": [
        ("2024-04-13", T("13 April 2024", "১৩ এপ্রিল ২০২৪"),
         T("Governing Body meeting", "পরিচালনা পর্ষদের সভা"),
         T("The Governing Body of People's Welfare Foundation met on 13 April 2024.",
           "১৩ এপ্রিল ২০২৪ তারিখে পিপলস ওয়েলফেয়ার ফাউন্ডেশনের পরিচালনা পর্ষদের সভা অনুষ্ঠিত হয়।"),
         None, "pwf_admin_panel/pwf_admin/images/main_slider/1348261997661ca1cbb0cc8.jpg"),
        ("2022-12-01", T("1 December 2022", "১ ডিসেম্বর ২০২২"),
         T("Partnership with PKSF launched", "পিকেএসএফ-এর সাথে অংশীদারিত্বের সূচনা"),
         T("People's Welfare Foundation launched its partnership with Palli Karma-Sahayak Foundation (PKSF) on 1 December 2022.",
           "১ ডিসেম্বর ২০২২ তারিখে পল্লী কর্ম-সহায়ক ফাউন্ডেশনের (পিকেএসএফ) সাথে পিপলস ওয়েলফেয়ার ফাউন্ডেশনের অংশীদারিত্বের সূচনা হয়।"),
         T("With PKSF", "পিকেএসএফ"), "pwf_admin_panel/pwf_admin/images/main_slider/1151266791644e10535fb69.jpg"),
        ("2020-03-25", T("25 March 2020", "২৫ মার্চ ২০২০"),
         T("Coronavirus awareness", "করোনাভাইরাস বিষয়ে সচেতনতা"),
         T("Awareness activities on the coronavirus across our working area.",
           "আমাদের কর্ম এলাকায় করোনাভাইরাস বিষয়ে সচেতনতামূলক কার্যক্রম।"),
         T("Bangladesh", "বাংলাদেশ"), None),
        ("2019-07-01", T("1 July 2019", "১ জুলাই ২০১৯"),
         T("Supplementary loan product introduced", "সম্পূরক ঋণ পণ্য চালু"),
         T("A new supplementary loan product was introduced for members.",
           "সদস্যদের জন্য একটি নতুন সম্পূরক ঋণ পণ্য চালু করা হয়।"),
         T("All branches", "সকল শাখা"), None),
        ("2019-05-01", T("1 May 2019", "১ মে ২০১৯"),
         T("New savings products introduced", "নতুন সঞ্চয় পণ্য চালু"),
         T("New savings products were introduced for members.",
           "সদস্যদের জন্য নতুন সঞ্চয় পণ্য চালু করা হয়।"),
         T("All branches", "সকল শাখা"), None),
        ("2011-07-25", T("25 July 2011", "২৫ জুলাই ২০১১"),
         T("245 people with disabilities assessed in Laksam Purba", "লাকসাম পূর্বে ২৪৫ জন প্রতিবন্ধী ব্যক্তির মূল্যায়ন"),
         T("People's Welfare Foundation took part in identifying people with disabilities and assessing the range of disability, together with the Upazila Social Welfare Office, Laksam. In Laksam Purba union, 245 people with disabilities were assessed.",
           "লাকসাম উপজেলা সমাজসেবা অফিসের সাথে পিপলস ওয়েলফেয়ার ফাউন্ডেশন প্রতিবন্ধী ব্যক্তিদের শনাক্তকরণ ও প্রতিবন্ধিতার মাত্রা নিরূপণে অংশ নেয়। লাকসাম পূর্ব ইউনিয়নে ২৪৫ জন প্রতিবন্ধী ব্যক্তির মূল্যায়ন করা হয়।"),
         T("Kaitra", "কৈত্রা"), None),
        ("2011-07-25", T("25 July 2011", "২৫ জুলাই ২০১১"),
         T("30 tube wells for safe drinking water", "নিরাপদ খাবার পানির জন্য ৩০টি নলকূপ"),
         T("We contributed and installed 30 tube wells for safe drinking water; more than 400 families now use safe, pure, arsenic-free water.",
           "বিশুদ্ধ খাবার পানির জন্য আমরা ৩০টি নলকূপ দিয়েছি ও স্থাপন করেছি; এখন ৪০০-এর বেশি পরিবার নিরাপদ, বিশুদ্ধ ও আর্সেনিকমুক্ত পানি ব্যবহার করছে।"),
         T("Kaitra", "কৈত্রা"), "pwf_admin_panel/pwf_admin/images/photo_gallery/15117255405c9673da97b2b.jpg"),
        ("2009-06-30", T("30 June 2009", "৩০ জুন ২০০৯"),
         T("Kaitra reaches 100% sanitation", "কৈত্রায় শতভাগ স্যানিটেশন"),
         T("The Foundation donated 295 sets of sanitary equipment to 295 families in Kaitra and made them aware of how to use sanitary latrines. The village now has 100 percent sanitation coverage.",
           "ফাউন্ডেশন কৈত্রার ২৯৫টি পরিবারকে ২৯৫ সেট স্যানিটারি সামগ্রী দিয়েছে এবং স্যানিটারি ল্যাট্রিন ব্যবহারে সচেতন করেছে। গ্রামটি এখন শতভাগ স্যানিটেশনের আওতায়।"),
         T("Kaitra", "কৈত্রা"), "pwf_admin_panel/pwf_admin/images/photo_gallery/15474808245c7a0a6ff2305.jpg"),
    ],
    # (title, [image paths])
    "notices": [
        (T("Picnic 2025", "বনভোজন ২০২৫"), [_D + "1984159961680cc9f382958.jpg"]),
        (T("Branch opening at Adda", "আড্ডা শাখার উদ্বোধন"),
         [_D + "1957559276680cc7567798b.jpg", _D + "1225013837680cc855de50f.jpg", _D + "1584787528680cc87aabfa9.jpg"]),
        (T("Citizen Charter, July 2023", "সিটিজেন চার্টার, জুলাই ২০২৩"), [_D + "86128083364afdb9a09dc7.jpg"]),
        (T("Term deposit refund", "মেয়াদি আমানত ফেরত"), [_D + "9846628845dea21a7203d9.jpg"]),
        (T("Warning notice about illegal microcredit operations", "বে-আইনী ক্ষুদ্রঋণ কার্যক্রম পরিচালনা করা বিষয়ক সতর্কীকরণ বিজ্ঞপ্তি"),
         ["pwf_admin_panel/pwf_admin/images/photo_gallery/5151080915f93b21923e21.png"]),
        (T("Citizen Charter", "সিটিজেন চার্টার"), ["pwf_admin_panel/pwf_admin/images/main_slider/21976451665cc82f43d081.jpg"]),
    ],
}

# ---------------------------------------------------------------------------
# Careers
# ---------------------------------------------------------------------------
CAREERS = {
    "title": T("Careers", "চাকরি"),
    "intro": T("Job circulars and recruitment notices from People's Welfare Foundation.",
               "পিপলস ওয়েলফেয়ার ফাউন্ডেশনের নিয়োগ বিজ্ঞপ্তি।"),
    "docs": [
        (T("Job advertisement", "নিয়োগ বিজ্ঞপ্তি"), _D + "6964496006715dbc444a49.pdf", "job-advertisement.pdf"),
    ],
    "images": [
        (T("Job circular", "নিয়োগ বিজ্ঞপ্তি"), "pwf_admin_panel/pwf_admin/images/main_slider/7102229456756c846ba1f0.jpg"),
    ],
    "apply": T("For questions about a vacancy, call 01710945924 or email hoque.emdad@gmail.com.",
               "নিয়োগ সংক্রান্ত তথ্যের জন্য কল করুন ০১৭১০৯৪৫৯২৪ অথবা ইমেইল করুন hoque.emdad@gmail.com।"),
}

# ---------------------------------------------------------------------------
# Photo gallery
# ---------------------------------------------------------------------------
_S = "pwf_admin_panel/pwf_admin/images/main_slider/"
_G = "pwf_admin_panel/pwf_admin/images/photo_gallery/"
GALLERY = {
    "title": T("Photo gallery", "ছবির গ্যালারি"),
    "intro": T("Moments from our work and our community.", "আমাদের কাজ ও জনগোষ্ঠীর কিছু মুহূর্ত।"),
    "albums": [
        {"id": "adda", "title": T("Loan disbursement launch at the Adda branch", "আড্ডা শাখার ঋণ বিতরণ শুভ উদ্বোধন"),
         "photos": [_S + f for f in ["4162837106793b0a2c871f.jpg", "15486254716793afe7855cb.jpg", "7322958946793afdc4e819.jpg",
                                      "3983666496793afc54a658.jpg", "10063304986793afa3c125c.jpg"]]},
        {"id": "flood-relief", "title": T("Gifts for flood victims, distributed by our Executive Director", "বন্যার্তদের মাঝে সংস্থার নির্বাহী পরিচালক উপহার সামগ্রী বিতরণ করছেন"),
         "photos": [_S + f for f in ["118297916966e921a36e8c4.jpg", "8787320766e92190683d4.jpg", "150092666066e92151d3bf6.jpg",
                                      "31103967866e92145cbd34.jpg", "67146543566e920ce63169.jpg", "59650616066e9212f2edc3.jpg",
                                      "85078004566e921156d92d.jpg"]]},
        {"id": "medical", "title": T("Free medical care and medicine for flood victims", "বন্যার্তদের মাঝে ফ্রি চিকিৎসা এবং ঔষধ বিতরণ"),
         "photos": [_S + f for f in ["182912880671f434ddd33e.jpg", "162175288671f43a0d0975.jpg", "396723809671f43c56f39b.jpg",
                                      "502850598671f43e7ca102.jpg", "1751351524671f445eb0ee2.jpg"]]},
        {"id": "governing-body", "title": T("Governing Body meeting, 13 April 2024", "পরিচালনা পর্ষদের সভা, ১৩ এপ্রিল ২০২৪"),
         "photos": [_S + f for f in ["1348261997661ca1cbb0cc8.jpg", "1231117334661ca1d6247ac.jpg", "962485068661ca1dee26d7.jpg",
                                      "1496127291661ca1e86c5f1.jpg", "193820010661ca1f6712fb.jpg", "982116790661ca200544b3.jpg",
                                      "1334222884661ca20735f3b.jpg", "989724630661ca20e531c7.jpg", "1939989939661ca21743cab.jpg"]]
                   + [_G + f for f in ["1604988644661ca2e92be0e.jpg", "1724063559661ca2e1b92f0.jpg", "556325739661ca2d7e11b3.jpg",
                                        "155475125661ca2d055df7.jpg", "1299258744661ca2c8df16e.jpg", "275922822661ca2c143e49.jpg",
                                        "2070413451661ca2b9cd7ff.jpg", "1139805484661ca2b13b7e3.jpg", "275801540661ca2a8bb4fc.jpg",
                                        "977327763661ca29fadace.jpg"]]},
        {"id": "pksf", "title": T("PKSF partnership agreement, 1 December 2022", "পিকেএসএফ অংশীদারিত্ব চুক্তি, ১ ডিসেম্বর ২০২২"),
         "photos": [_S + "1151266791644e10535fb69.jpg", _S + "98706343644e1064d75be.jpg",
                    _G + "109776651764046d8ad3b08.jpg", _G + "213140678664046d80c4392.jpg", _G + "129225635464046d78aeb33.jpg"]},
        {"id": "sewing", "title": T("Sewing machine training and handover", "সেলাই মেশিন প্রশিক্ষণ ও হস্তান্তর"),
         "photos": [_S + "4985980035cd68e12e57c0.jpg", _S + "1473637715cd68ebe0a1f4.jpg",
                    _G + "8368408305c967522b736a.jpg", _G + "17725814795c94da844eda2.jpg"]},
        {"id": "education", "title": T("Education program", "শিক্ষা কার্যক্রম"),
         "photos": [_G + "16991903845c9671b0c19a6.jpg", _G + "12811157315c96718792205.jpg"]},
        {"id": "water", "title": T("Tube wells and sanitation", "নলকূপ ও স্যানিটেশন"),
         "photos": [_G + f for f in ["15117255405c9673da97b2b.jpg", "2847566445c7a0a0d99c8f.jpg", "20153325585c7a0ad155296.JPG",
                                      "15474808245c7a0a6ff2305.jpg", "14680488765c9675a588b47.jpg"]]},
        {"id": "plantation", "title": T("Tree planting program", "বৃক্ষরোপণ কর্মসূচি"),
         "photos": [_G + "6414478635c96735419ef6.jpg"]},
        {"id": "events", "title": T("Meetings and events", "সভা ও অনুষ্ঠান"),
         "photos": [_G + "465400493660408ce0cdc4.jpg", _G + "15378358796604090645b6e.jpg", _G + "199088901364f93651dfa88.JPG",
                    _G + "212787461964f9362db6b7f.JPG", _G + "19211614755c9672899d12b.jpg", _G + "119779258363d4f0ef81127.jpg",
                    _G + "145455375466e920a595e1c.jpg", _G + "1111816010661e56e0edac1.jpg", _G + "1719172395661e56b69e26d.jpg"],
         # captions for individual photos in this album
         "captions": {
             _G + "465400493660408ce0cdc4.jpg": T("Meeting at the Cumilla Deputy Commissioner's Office", "কুমিল্লা জেলা প্রশাসকের কার্যালয়ে সভা"),
             _G + "15378358796604090645b6e.jpg": T("Protest rally", "প্রতিবাদ সমাবেশ"),
             _G + "199088901364f93651dfa88.JPG": T("NGO event", "এনজিও অনুষ্ঠান"),
             _G + "212787461964f9362db6b7f.JPG": T("NGO event", "এনজিও অনুষ্ঠান"),
             _G + "19211614755c9672899d12b.jpg": T("Cheque received from the former Prime Minister", "সাবেক প্রধানমন্ত্রীর কাছ থেকে চেক গ্রহণ"),
             _G + "119779258363d4f0ef81127.jpg": T("People's Welfare Foundation", "পিপলস ওয়েলফেয়ার ফাউন্ডেশন"),
         }},
    ],
}

# ---------------------------------------------------------------------------
# Contact & donate
# ---------------------------------------------------------------------------
CONTACT = {
    "title": T("Contact us", "যোগাযোগ"),
    "intro": T("Visit our head office in Kaitra, call us, or write to us.",
               "কৈত্রায় আমাদের প্রধান কার্যালয়ে আসুন, ফোন করুন অথবা লিখুন।"),
    "visit": T("Visit us", "আমাদের ঠিকানা"),
    "call_write": T("Call or write", "ফোন বা ইমেইল"),
    "directions": T("Open in Google Maps", "গুগল ম্যাপে খুলুন"),
    "branches_title": T("Branch contacts", "শাখার যোগাযোগ"),
    "branches_text": T("Branch managers' phone numbers and emails are listed on the Our team page.",
                       "শাখা ব্যবস্থাপকদের ফোন নম্বর ও ইমেইল আমাদের টিম পাতায় দেওয়া আছে।"),
}

DONATE = {
    "title": T("Support our work", "আমাদের পাশে থাকুন"),
    "intro": T("Your support helps families in rural Cumilla get clean water, early education and a way to earn.",
               "আপনার সহায়তায় গ্রামীণ কুমিল্লার পরিবারগুলো পাবে নিরাপদ পানি, শিশুদের প্রাথমিক শিক্ষা ও আয়ের সুযোগ।"),
    "how_title": T("How to give", "কীভাবে সহায়তা করবেন"),
    "mobile": T("Mobile wallet", "মোবাইল ব্যাংকিং"),
    "bank": T("Bank transfer", "ব্যাংক ট্রান্সফার"),
    "contact_first": T("To donate, please call or email us and we will share our payment details and answer any questions.",
                       "সহায়তা করতে অনুগ্রহ করে ফোন বা ইমেইল করুন; আমরা পেমেন্টের তথ্য জানাব এবং আপনার প্রশ্নের উত্তর দেব।"),
    "uses_title": T("What your support does", "আপনার সহায়তা যা করে"),
    "uses": [
        T("Safe drinking water and sanitary latrines for village families", "গ্রামের পরিবারের জন্য নিরাপদ খাবার পানি ও স্যানিটারি ল্যাট্রিন"),
        T("Pre-primary schooling for children who would otherwise miss out", "যেসব শিশু অন্যথায় বঞ্চিত হতো, তাদের প্রাক-প্রাথমিক শিক্ষা"),
        T("Wheelchairs and support for people with disabilities", "প্রতিবন্ধী ব্যক্তিদের জন্য হুইলচেয়ার ও সহায়তা"),
        T("Training and tools, such as sewing machines, so families can earn", "পরিবারের আয়ের জন্য প্রশিক্ষণ ও সরঞ্জাম, যেমন সেলাই মেশিন"),
        T("Relief and free medical care during floods and emergencies", "বন্যা ও দুর্যোগে ত্রাণ ও বিনামূল্যে চিকিৎসা"),
    ],
    "other_title": T("Other ways to help", "সহায়তার অন্যান্য উপায়"),
    "other": T("Partner with us on a project, or volunteer your skills. Read our annual reports and audits to see how funds are used.",
               "কোনো প্রকল্পে আমাদের অংশীদার হোন অথবা আপনার দক্ষতা দিয়ে স্বেচ্ছাসেবা দিন। তহবিল কীভাবে ব্যবহৃত হয় তা জানতে আমাদের বার্ষিক প্রতিবেদন ও অডিট দেখুন।"),
}

# ---------------------------------------------------------------------------
# Home page slideshow: the photos from the old website's slider, newest first.
# Each slide is (photo, caption). To change the slideshow, edit this list.
# ---------------------------------------------------------------------------
HOME["slides"] = [
    (p, album["title"])
    for album in GALLERY["albums"]
    for p in album["photos"]
    if p.startswith(_S)
]
