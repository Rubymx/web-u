# WEB-U site content (English). Every page of the site is generated from this file.
# Rule: no invented clients, results, awards, prices, team facts or contact details.

SERVICES = [
 dict(slug="website-design-development", icon="web", name="Website Design & Development",
  short="Professional websites for entrepreneurs, small businesses, corporate brands and international companies.",
  h1="Websites that look sharp and bring in business.",
  lead="A custom-designed, responsive website built around one goal: turning visitors into customers. Designed for your brand, developed for speed, ready to grow with you.",
  mock="corporate",
  intro="Your website is often the first conversation a customer has with your business. We design it like one: clear about who you are, what you offer and what the visitor should do next. Every site is designed from scratch for your brand, then developed on a stack your team can actually update.",
  benefits=[("Built to convert","Clear calls to action, contact forms and lead capture placed where visitors are ready to act."),
            ("Perfect on every screen","Mobile-first layouts tested on phones, tablets and large desktop screens."),
            ("Found on Google","Clean code, fast loading and SEO foundations from day one."),
            ("Easy to update","A content management system so you can edit text, images and pages yourself.")],
  features=["Custom design","Responsive development","Contact forms","Lead generation","SEO foundations","CMS integration","Analytics setup","Multilingual ready","Online menu & QR code"],
  for_whom=["Entrepreneurs","Small businesses","Corporate brands","Service providers","International companies"],
  faqs=[("How long does a website take?","It depends on the number of pages, the content and the features. A Landing Page or Starter Website is delivered in one week once we have your answers and photos. Larger sites get their timeline in your written quote, before we start."),
        ("Can I update the website myself?","Yes. We connect a content management system and show you how to edit pages, text and images without touching code."),
        ("Do you write the content?","We can. We help structure your message and can write or polish your page content, in one or several languages."),
        ("Will my website work on phones?","Every site is designed mobile-first and tested on real screen sizes before launch.")]),
 dict(slug="ecommerce-development", icon="cart", name="E-commerce Development",
  short="Online stores on Shopify, WooCommerce or custom platforms, built to sell.",
  h1="Online stores built to sell, everywhere.",
  lead="From your first ten products to a multilingual catalogue, we build e-commerce experiences that make buying simple, secure and fast.",
  mock="shop",
  intro="Selling online is more than a product grid. Customers need to find the right product, trust your store, pay the way they prefer and get their order quickly. We design the full journey, connect payments and shipping, and set up the tools you need to manage inventory day to day.",
  benefits=[("Smooth checkout","Fewer steps, clear costs and trusted payment options to reduce abandoned carts."),
            ("Sell internationally","Multiple languages, currencies and shipping zones when you are ready to expand."),
            ("Easy management","Products, stock, orders and promotions managed from one dashboard."),
            ("Optimized to convert","Product pages, search and recommendations designed around buying behaviour.")],
  features=["Shopify","WooCommerce","Custom e-commerce","Product catalogues","Shopping carts","Payment gateway integration","Shipping integration","Inventory management","Multilingual commerce","Conversion optimization"],
  for_whom=["Online retailers","E-commerce brands","Retail stores going online","Restaurants selling online","Wholesalers"],
  faqs=[("Shopify or WooCommerce: which one is right for me?","Shopify is a hosted platform that is quick to launch and easy to run. WooCommerce runs on WordPress and gives more control over hosting and customization. We recommend one after looking at your catalogue, budget and growth plans. Read our <a href=\"{blog:shopify-vs-woocommerce}\">Shopify vs WooCommerce guide</a>."),
        ("Which payment methods can you connect?","We connect the payment gateways supported by your platform and country, such as card payments, digital wallets and local methods."),
        ("Can you migrate my existing store?","Yes. We can move products, customers and order history to a new platform and set up redirects to protect your search rankings."),
        ("Can I sell in several countries?","Yes. We set up languages, currencies, taxes and shipping zones for each market you target.")]),
 dict(slug="custom-web-development", icon="code", name="Custom Web Development",
  short="Portals, booking systems, dashboards and business applications built around your processes.",
  h1="Custom platforms for the way you work.",
  lead="When off-the-shelf tools fall short, we design and build web applications that fit your business: client portals, booking systems, dashboards and internal tools.",
  mock="dashboard",
  intro="Many businesses run on spreadsheets, emails and disconnected apps. A custom web platform brings it together: one place for your clients, your team and your data. We start with your process, design the screens with you, then build secure, maintainable software.",
  benefits=[("Fits your process","Built around how your business actually works, not the other way around."),
            ("Saves time","Automates repetitive tasks and removes double data entry."),
            ("Secure by design","Role-based access, secure authentication and protected data."),
            ("Scales with you","A clean architecture that can grow with new features and users.")],
  features=["Client portals","Booking & reservation systems","Dashboards & reporting","Business applications","API integrations","User accounts & roles","Payments & invoicing","Admin back-office"],
  for_whom=["Startups","Professional services","Hotels and hospitality","Real estate agencies","Corporate teams"],
  faqs=[("Do I need custom development or an existing tool?","Often an existing tool is enough. We tell you honestly when it is, and recommend custom work only when it brings clear value."),
        ("Who owns the code?","The project agreement defines ownership. In most projects the code and data belong to you."),
        ("Can you connect to the tools we already use?","Yes, when those tools provide an API. CRMs, accounting software, calendars and payment providers usually do."),
        ("How do you keep the project on track?","We work in short phases, show progress regularly and agree on priorities with you at each step.")]),
 dict(slug="branding-visual-identity", icon="brand", name="Branding & Visual Identity",
  short="Brand strategy, logo development, visual systems and consistent digital assets.",
  h1="A brand people recognize at first glance.",
  lead="Strategy, logo, colours, typography and graphic assets: a complete visual identity that looks consistent on your website, social media and everything in between.",
  mock="brand",
  intro="A strong brand makes every other marketing effort work harder. We define what makes your business different, then translate it into a visual system: logo, colour palette, typography, imagery style and templates that your team can use with confidence.",
  benefits=[("Instant recognition","A distinctive look that customers remember and trust."),
            ("Consistency everywhere","One system applied across website, social media, documents and ads."),
            ("Ready-to-use assets","Logo files, templates and graphics delivered in the formats you need."),
            ("Clear guidelines","A brand guide so everyone uses your identity correctly.")],
  features=["Brand strategy","Logo development","Colour palette","Typography system","Visual guidelines","Social media templates","Graphic assets","Brand refresh"],
  for_whom=["New businesses","Startups","Rebranding companies","Restaurants and hotels","Professional firms"],
  faqs=[("Can you refresh my existing logo instead of replacing it?","Yes. A refresh keeps the recognition you have built while modernizing the details."),
        ("What files will I receive?","Logo files for print and screen, colour codes, fonts and the templates included in your project."),
        ("Do you also design social media content?","We create templates and graphic assets your team can reuse for social media and marketing."),
        ("Do I need branding before a website?","It helps, but it is not required. We can define essential brand elements as part of a website project.")]),
 dict(slug="seo-google-visibility", icon="search", name="SEO & Google Visibility",
  short="Technical SEO, keyword strategy, local SEO and organic visibility on Google.",
  h1="Be found the moment customers search.",
  lead="Technical SEO, content strategy and local visibility so the right people find your business on Google, in your city or across borders.",
  mock="seo",
  intro="Search engines reward websites that are fast, well structured and genuinely useful. We audit your site, fix technical issues, research the words your customers really use and build pages that answer them. For local businesses, we optimize your Google Business Profile so you appear on the map.",
  benefits=[("More qualified visitors","People who search for what you offer, at the moment they need it."),
            ("Local presence","A complete Google Business Profile and local signals for map results."),
            ("Long-term growth","Organic traffic that keeps working without paying for every click."),
            ("Clear reporting","Search Console and analytics data explained in plain language.")],
  features=["Technical SEO audit","Site architecture","Keyword strategy","Metadata optimization","Local SEO","Google Business Profile","Search Console setup","Content recommendations","International SEO (hreflang)"],
  for_whom=["Local businesses","Restaurants","Real estate","Professional services","E-commerce stores"],
  faqs=[("How long does SEO take to show results?","SEO is a long-term effort. Technical fixes can help quickly, while rankings for competitive searches usually build over several months."),
        ("Can you guarantee first place on Google?","No one can honestly guarantee rankings. We focus on the factors that are proven to matter and report progress transparently."),
        ("Do you work on Google Business Profile?","Yes. We complete and optimize your profile, categories, photos and information so you appear in local results."),
        ("Can you do SEO in several languages?","Yes. We structure multilingual sites with proper hreflang tags and translated metadata for each market.")]),
 dict(slug="ai-automation", icon="ai", name="AI & Automation",
  short="AI assistants, chatbots, CRM integration and workflow automation.",
  h1="Let AI handle the busywork.",
  lead="AI assistants, chatbots, CRM integrations and automated workflows that answer customers faster and free your team for work that matters.",
  mock="chat",
  intro="Many daily tasks follow the same pattern: answering common questions, qualifying leads, copying data between tools, sending follow-ups. We identify where automation saves the most time, then connect your website, CRM and business tools with reliable workflows and AI assistants that stay on-brand.",
  benefits=[("Faster answers","An assistant that responds to common questions at any hour."),
            ("No lost leads","Form submissions flow straight into your CRM with automatic follow-ups."),
            ("Less manual work","Repetitive tasks between your tools run automatically."),
            ("Human when it matters","Clear hand-off to your team for complex requests.")],
  features=["AI assistants","Website chatbots","CRM integration","Lead qualification","Workflow automation","Email follow-ups","Appointment scheduling","Internal knowledge assistants"],
  for_whom=["Small businesses","E-commerce","Hotels and restaurants","Real estate","Professional services"],
  faqs=[("Will a chatbot replace my customer service?","No. It handles common questions and routes complex requests to your team, so people get faster answers either way."),
        ("Which CRMs can you connect?","Most popular CRMs and business tools offer integrations or APIs. We confirm compatibility during the discovery phase."),
        ("Is my customer data safe?","We design automations with data protection in mind and only share the information each tool needs."),
        ("Where should a small business start?","Usually with lead capture and follow-up: it is simple to set up and the time saved is immediate.")]),
 dict(slug="website-redesign", icon="refresh", name="Website Redesign",
  short="Transform outdated websites into modern, fast and high-performing experiences.",
  h1="Your website, reborn.",
  lead="We transform outdated websites into modern, responsive and high-performing experiences, without losing the search rankings you have built.",
  mock="redesign",
  intro="An outdated website costs you customers quietly: slow pages, layouts that break on phones and a look that no longer matches your business. We review what works today, keep what has value, and rebuild the rest with a modern design, clean code and a careful migration plan.",
  benefits=[("Modern first impression","A design that reflects the quality of your business today."),
            ("Faster pages","Optimized code and images for quick loading on every connection."),
            ("Rankings protected","Redirects and SEO migration so you keep your Google visibility."),
            ("Better results","Clearer journeys and calls to action that turn visits into leads.")],
  features=["Website audit","UX review","New visual design","Responsive rebuild","Content migration","SEO redirects","Speed optimization","Platform migration"],
  for_whom=["Businesses with an outdated site","Companies changing platforms","Brands after a rebrand","Growing companies"],
  faqs=[("How do I know it is time to redesign?","If your site is hard to use on a phone, slow, hard to update or no longer matches your business, it is time. Read <a href=\"{blog:website-redesign-when-is-it-time}\">our guide</a>."),
        ("Will I lose my Google rankings?","Not if the migration is done properly. We map old pages to new ones and set up redirects before launch."),
        ("Can you keep my existing content?","Yes. We migrate the content worth keeping and help improve what needs it."),
        ("Can you move me from a website builder to a new platform?","Yes. We regularly migrate sites from website builders to more flexible platforms.")]),
 dict(slug="maintenance-support", icon="shield", name="Maintenance & Support",
  short="Updates, security, performance monitoring and technical assistance.",
  h1="Your website, always in good hands.",
  lead="Updates, security, backups, performance monitoring and a team to call when you need a change. You run your business; we keep your website running.",
  mock="monitor",
  intro="A website is never really finished. Software needs updates, content changes, and security threats evolve. Our maintenance plans keep your site secure, fast and up to date, with a clear process for requesting changes and getting help.",
  benefits=[("Peace of mind","Regular updates and backups so problems are prevented, not repaired."),
            ("Security first","Monitoring and protection against common threats."),
            ("Steady performance","Speed and uptime checks with fixes when something slips."),
            ("Help when you need it","A simple way to request edits and technical assistance.")],
  features=["Software & plugin updates","Security monitoring","Regular backups","Uptime monitoring","Performance checks","Content updates","Technical assistance","Monthly report"],
  for_whom=["Any business with a website","E-commerce stores","Corporate websites","Websites built by another agency"],
  faqs=[("Can you maintain a website you did not build?","Yes. We start with a technical review, then take over updates and support."),
        ("What happens if my site goes down?","Monitoring alerts us, and we work to restore it as quickly as possible according to your plan."),
        ("Are content updates included?","Plans can include a set amount of content updates each month. Larger changes are quoted separately."),
        ("Is there a long-term commitment?","Plan terms are defined in your agreement. We aim to keep clients because the service is useful, not because of the contract.")]),
]

INDUSTRIES = [
 dict(slug="small-business", icon="store", name="Small Business",
  short="A professional presence that brings in local customers.",
  h1="Big presence. Small-business budget.",
  lead="Customers check you online before they call, visit or buy. We give small businesses a professional website and Google visibility that competes with much bigger names.",
  challenges=["No time to manage a website or social media","An outdated or missing website","Hard to stand out from larger competitors","Unclear which digital tools are worth it"],
  solutions=["A clear, professional website that is simple to update","Google Business Profile and local SEO to appear on the map","Contact forms and booking that work while you are busy","Step-by-step growth: start focused, add features later"],
  services=["website-design-development","seo-google-visibility","maintenance-support","branding-visual-identity"]),
 dict(slug="startups", icon="rocket", name="Startups",
  short="Launch fast, look credible, iterate quickly.",
  h1="Launch fast. Look established.",
  lead="Investors, partners and first customers judge you online. We help startups launch a credible brand and product presence quickly, then evolve it as you grow.",
  challenges=["Need to launch quickly with limited resources","Must look credible next to established players","Product and message change often","Need data to learn what works"],
  solutions=["Brand essentials and a launch website in focused phases","Landing pages for products, waitlists and campaigns","A flexible CMS your team can update daily","Analytics and conversion tracking from day one"],
  services=["branding-visual-identity","website-design-development","custom-web-development","ai-automation"]),
 dict(slug="ecommerce", icon="bag", name="E-commerce",
  short="Stores that convert browsers into buyers.",
  h1="More visitors. More checkouts.",
  lead="Whether you are launching your first store or scaling across borders, we build e-commerce experiences that make buying effortless.",
  challenges=["Visitors leave before completing checkout","Managing stock and orders takes too much time","Hard to be found among big marketplaces","Expanding to new countries feels complex"],
  solutions=["Conversion-focused product pages and a short checkout","Inventory, shipping and payment integrations","SEO for categories and products","Multilingual and multi-currency setup"],
  services=["ecommerce-development","seo-google-visibility","ai-automation","maintenance-support"]),
 dict(slug="restaurants-hospitality", icon="food", name="Restaurants & Hospitality",
  short="Menus, reservations and bookings that fill tables and rooms.",
  h1="Fill tables. Fill rooms.",
  lead="Hungry customers and travellers decide in seconds. We create beautiful, fast websites with menus, reservations and local visibility for restaurants, cafés and hotels.",
  challenges=["Menus out of date or only available as PDFs","Dependence on third-party booking and delivery platforms","Guests cannot find opening hours or directions quickly","Reviews and photos scattered across platforms"],
  solutions=["Online menu with a QR code for your tables and windows","Mobile-first menus that are easy to update","Direct reservation and booking integrations","Google Business Profile with up-to-date hours and photos","Multilingual pages for tourists and international guests"],
  services=["website-design-development","seo-google-visibility","custom-web-development","branding-visual-identity"]),
 dict(slug="real-estate", icon="home", name="Real Estate",
  short="Listings, lead capture and a brand clients trust.",
  h1="Show properties. Capture serious buyers.",
  lead="We build real estate websites with attractive listings, smart search and lead capture, for agents, agencies and developers.",
  challenges=["Listings that are hard to browse on phones","Leads lost between portals, emails and spreadsheets","Competing with large listing portals","Presenting new developments to international buyers"],
  solutions=["Property listings with filters, galleries and maps","Lead capture connected to your CRM","Local SEO for neighbourhoods and property types","Multilingual project pages for international buyers"],
  services=["custom-web-development","website-design-development","ai-automation","seo-google-visibility"]),
 dict(slug="professional-services", icon="brief", name="Professional Services",
  short="Credibility, clarity and a steady flow of qualified enquiries.",
  h1="Expertise, made visible.",
  lead="Lawyers, accountants, consultants, clinics and agencies win clients on trust. We create websites that communicate expertise and make it easy to book a first meeting.",
  challenges=["Services are complex and hard to explain online","Prospects compare several firms before calling","Appointment scheduling takes back-and-forth emails","Content and expertise are not visible on Google"],
  solutions=["Clear service pages with structured explanations and FAQs","Online appointment booking integration","Articles and resources that build authority and SEO","A brand that reflects your professionalism"],
  services=["website-design-development","seo-google-visibility","ai-automation","branding-visual-identity"]),
 dict(slug="retail", icon="tag", name="Retail",
  short="Connect your physical store with online customers.",
  h1="Your store, open online 24/7.",
  lead="We help retailers connect the in-store experience with online shopping, local search and click-and-collect.",
  challenges=["Customers search online before visiting the store","Product availability is not visible online","Competition from large online retailers","Managing online and in-store inventory separately"],
  solutions=["A website or store that showcases products and stock","Local SEO so nearby shoppers find you","Click-and-collect and online ordering","Inventory integration between channels when possible"],
  services=["ecommerce-development","seo-google-visibility","website-design-development","maintenance-support"]),
 dict(slug="corporate-enterprise", icon="building", name="Corporate & Enterprise",
  short="Scalable platforms, governance and multilingual reach.",
  h1="Digital at enterprise scale.",
  lead="For corporations and international companies, we design and build multilingual websites and custom platforms with the governance, security and performance large organizations need.",
  challenges=["Multiple teams, markets and languages to coordinate","Legacy systems that are hard to integrate","Strict security, accessibility and compliance requirements","Brand consistency across many pages and regions"],
  solutions=["Scalable content architecture and multilingual structure","API integrations with existing systems","Accessibility, security and performance best practices","Design systems that keep every page on-brand"],
  services=["custom-web-development","website-design-development","ai-automation","maintenance-support"]),
]

# Demo projects. These are NOT real clients: every one is labelled as a demo concept.
PROJECTS = [
 dict(slug="northfield-partners", name="Northfield Partners", cat="corporate", catname="Corporate websites",
  pal=dict(bg="#ffffff",ink="#14213d",acc="#f4cc28",img="linear-gradient(135deg,#9ec5ff,#14213d)",tile="#eef2f8",shot="#dfe8f5"),
  summary="A corporate website concept for a fictional international consulting group.",
  goal="Present a multi-service consulting firm to clients in several countries with clear service lines and a confident, trustworthy tone.",
  build=["Multilingual corporate site structure","Service and sector pages","Insights / articles section","Offices and contact hub","Careers section"],
  services=["website-design-development","seo-google-visibility","branding-visual-identity"]),
 dict(slug="peak-supply-co", name="Peak Supply Co.", cat="ecommerce", catname="E-commerce stores",
  pal=dict(bg="#fffaf0",ink="#1f2a1f",acc="#ff7a59",img="linear-gradient(160deg,#ffd9a8,#ff7a59)",tile="#f3eadb",shot="#ffe1cc",cols=4),
  summary="An e-commerce concept for a fictional outdoor equipment brand.",
  goal="Sell technical outdoor gear online with rich product pages, filters by activity and a quick mobile checkout.",
  build=["Product catalogue with filters","Product comparison","Fast mobile checkout","Shipping and returns integration","Multilingual and multi-currency store"],
  services=["ecommerce-development","seo-google-visibility","maintenance-support"]),
 dict(slug="maison-lumiere", name="Maison Lumière", cat="luxury", catname="Luxury brands",
  pal=dict(bg="#111111",ink="#f4efe6",acc="#c9a96e",img="linear-gradient(150deg,#3a3127,#c9a96e)",tile="#1d1b18",shot="#e9e1d3",serif=True,center=True),
  summary="A luxury brand website concept for a fictional fragrance house.",
  goal="Create an immersive, editorial experience that tells the story of each collection while keeping the path to purchase elegant and simple.",
  build=["Editorial collection pages","Immersive product storytelling","Boutique locator","Private appointment requests","Online store integration"],
  services=["branding-visual-identity","ecommerce-development","website-design-development"]),
 dict(slug="casa-verde-trattoria", name="Casa Verde Trattoria", cat="restaurants", catname="Restaurants",
  pal=dict(bg="#fbf6ec",ink="#24331f",acc="#d9472b",img="linear-gradient(140deg,#f6c27a,#d9472b)",tile="#efe4cf",shot="#e7f0dc"),
  summary="A restaurant website concept for a fictional Italian trattoria.",
  goal="Make it effortless to check the menu, book a table and find the restaurant, in two languages for locals and tourists.",
  build=["Mobile-first menu","Table reservation integration","Events and private dining pages","Google Business Profile optimization","Bilingual content"],
  services=["website-design-development","seo-google-visibility","branding-visual-identity"]),
 dict(slug="harbor-key-realty", name="Harbor & Key Realty", cat="realestate", catname="Real estate",
  pal=dict(bg="#ffffff",ink="#0f3b47",acc="#3dd6a0",img="linear-gradient(150deg,#8fd3f4,#0f3b47)",tile="#e8f3f3",shot="#d8f1ea"),
  summary="A real estate platform concept for a fictional coastal agency.",
  goal="Let buyers search listings by area and budget, save favourites and contact the right agent, with every lead going straight to the CRM.",
  build=["Property search with filters and map","Listing pages with galleries","Saved favourites","CRM-connected lead forms","Neighbourhood guides for SEO"],
  services=["custom-web-development","ai-automation","seo-google-visibility"]),
 dict(slug="clarity-law", name="Clarity Law", cat="professional", catname="Professional services",
  pal=dict(bg="#f7f7f5",ink="#202020",acc="#5ab8ff",img="linear-gradient(140deg,#d7e9ff,#5ab8ff)",tile="#ebebe7",shot="#e3eefb",serif=True),
  summary="A professional services website concept for a fictional law firm.",
  goal="Explain practice areas in plain language, build trust through expertise and let prospects book a first consultation online.",
  build=["Practice area pages with FAQs","Lawyer profiles","Online consultation booking","Legal resources and articles","Accessible, fast design"],
  services=["website-design-development","seo-google-visibility","ai-automation"]),
 dict(slug="atelier-nord", name="Atelier Nord", cat="creative", catname="Creative businesses",
  pal=dict(bg="#f4cc28",ink="#202020",acc="#202020",img="linear-gradient(140deg,#ffffff,#b9a6ff)",tile="#ffe27a",shot="#fff4c2"),
  summary="A portfolio website concept for a fictional architecture and design studio.",
  goal="Showcase projects with large imagery and a bold identity, while keeping the studio easy to contact.",
  build=["Project portfolio with filters","Large image galleries","Studio and process pages","Press and publications","Contact and enquiry form"],
  services=["branding-visual-identity","website-design-development"]),
 dict(slug="bookflow", name="BookFlow", cat="platforms", catname="Custom web platforms",
  pal=dict(bg="#ffffff",ink="#1d1b3a",acc="#b9a6ff",img="linear-gradient(140deg,#efeaff,#b9a6ff)",tile="#f3f0ff",shot="#ece7ff",cols=4),
  summary="A booking platform concept for a fictional network of wellness studios.",
  goal="Let clients book classes across several locations, manage memberships and pay online, with a dashboard for studio managers.",
  build=["Class schedule and booking","Memberships and payments","Client accounts","Manager dashboard and reports","Automated reminders"],
  services=["custom-web-development","ai-automation","maintenance-support"]),
]

PACKAGES = [
 dict(key="landing", name="Landing Page", price="$499", forw="A single high-converting page for a product, offer, event or campaign.",
  inc=["One custom-designed page","Mobile-first layout","Lead capture form","Basic SEO setup","Analytics ready"]),
 dict(key="starter", name="Starter Website", price="$799", forw="For entrepreneurs and small businesses getting online.",
  inc=["Up to 5 pages","Custom design on your branding","Contact form","Google Business Profile setup","SEO foundations"]),
 dict(key="business", name="Business Website", price="$1,499", forw="For established and growing businesses.", pop=True,
  inc=["Up to 10 pages","Content management system","Lead capture and analytics","SEO foundations and Search Console","Blog or news section"]),
 dict(key="premium", name="Premium Website", price="$2,499", forw="For ambitious brands requiring fully custom design.",
  inc=["Fully custom design and interactions","Advanced animations","Content strategy","Multilingual-ready structure","Priority support at launch"]),
 dict(key="ecommerce", name="E-commerce", price="$1,899", forw="For businesses selling products online.",
  inc=["Shopify, WooCommerce or custom store","Product catalogue setup","Payment and shipping integration","Inventory tools","Conversion-focused checkout"]),
 dict(key="enterprise", name="Enterprise", price="", forw="For complex corporate projects and custom digital platforms.",
  inc=["Discovery and technical planning","Custom platform or portal","Integrations with existing systems","Multilingual architecture","Dedicated project management"]),
]
ADDONS = ["Branding & logo","Translation","Extra languages","Extra pages","AI chatbot","CRM integration","Online booking","Photography direction","Advanced SEO campaign"]
RECURRING = [
 ("shield","Website maintenance","Updates, backups, security monitoring and fixes so your site stays healthy."),
 ("web","Hosting","Fast, secure hosting with SSL certificate and uptime monitoring."),
 ("search","SEO","Monthly optimization, content recommendations and Search Console reporting."),
 ("gear","Technical support","A simple way to request help and technical changes when you need them."),
 ("refresh","Content management","We update your pages, products, menus or articles for you."),
 ("ai","AI and automation","Chatbots, lead follow-ups and workflows maintained and improved over time."),
]
PRICE_FACTORS = [
 ("Number of pages and templates","Each unique page layout needs its own design and development."),
 ("Design level","A refined template, a custom design or a fully custom experience with advanced animations."),
 ("Features and integrations","Booking, payments, member areas, CRM or other tools you need to connect."),
 ("E-commerce scope","Number of products, variants, payment methods, shipping rules and markets."),
 ("Content","We write your texts for free. Translation and photography direction are extra."),
 ("Languages","Each additional language adds translation, setup and SEO work."),
 ("Timeline","Urgent launches may require extra resources."),
]

POSTS = [
 dict(slug='do-social-media-bring-customers', cat='Social media', title='Does Social Media Bring Customers? The Numbers.', desc='Social media and Facebook ads: what recent numbers say about turning followers into customers, and what it takes.', excerpt='Posts, ads, leads: what the recent numbers say about turning social media into customers.', pal=("#f4cc28","#202020","#ffffff"),
  body='<p>"Does social media actually bring customers, or is it just likes?" Fair question. Here is what recent numbers say.</p>\n<h2>Social media pushes people to buy</h2>\n<p>In a survey of 4,044 consumers in the US, the UK, Canada and Australia, 81% said social media drives them to make impulse purchases (<a href="https://www.globenewswire.com/news-release/2025/01/07/3005527/0/en/index.html" target="_blank" rel="noopener">Sprout Social Index, 2025</a>). People see, want, and act, often within minutes.</p>\n<h2>Facebook ads: the numbers</h2>\n<p>WordStream analyzed 452 US Facebook ad campaigns aimed at getting leads, from April 2025 to June 2026 (median values) (<a href="https://www.wordstream.com/blog/facebook-ads-benchmarks-2026" target="_blank" rel="noopener">WordStream, 2026</a>):</p>\n<ul><li><strong>2.70%</strong> of people who see the ad click it.</li><li><strong>8.54%</strong> of those who click leave their contact details.</li><li><strong>US$1.80</strong> per click.</li><li><strong>US$27.39</strong> per lead.</li></ul>\n<p>Careful: a lead is a request for information, not a sale. What happens next depends on your offer, your speed to answer and the page people land on.</p>\n<h2>What makes the difference</h2>\n<ul><li>A page that convinces: an ad that leads to a weak page wastes the click.</li><li>Fast answers: 73% of the same consumers say they would buy from a competitor if a brand doesn\'t respond on social media (<a href="https://www.globenewswire.com/news-release/2025/01/07/3005527/0/en/index.html" target="_blank" rel="noopener">Sprout Social</a>).</li><li>Consistency: regular posts make the ad feel familiar.</li></ul>\n<h2>We put it together</h2>\n<p>Posts, ads, and the page they lead to: we build the whole path, so the clicks you pay for have somewhere good to land. No promise of results, just a setup built to convert.</p>\n<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}">Turn my followers into customers <span aria-hidden="true">→</span></a></p>'),
 dict(slug='visibility-takes-consistency', cat='Social media', title='A Website Is the Start. Consistency Does the Rest.', desc="Being visible online isn't just a website. It's a website, Google and social media kept alive week after week.", excerpt="Investing in visibility isn't only a website. It's showing up, week after week.", pal=("#f4cc28","#202020","#ffffff"),
  body='<p>You launch your website. Great. Then nothing changes for six months: no posts, no new photos, the Facebook page asleep since last summer. Customers notice.</p>\n<h2>Visibility is a habit</h2>\n<p>Being visible online rests on three things that work together: a website that convinces, a Google Business Profile that\'s up to date, and social media that stay alive. Take one away and the other two work less well.</p>\n<h2>Customers expect you to answer</h2>\n<p>In a survey of 4,044 consumers in the US, the UK, Canada and Australia, 73% said they would buy from a competitor if a brand doesn\'t respond on social media (<a href="https://www.globenewswire.com/news-release/2025/01/07/3005527/0/en/index.html" target="_blank" rel="noopener">Sprout Social Index, 2025</a>). A page that stays silent sends customers elsewhere.</p>\n<h2>What consistency looks like</h2>\n<ul><li>Regular posts, even short ones, that show your products and your work.</li><li>Messages and comments that get an answer.</li><li>Hours, photos and news kept up to date on Google.</li><li>A website that follows: new services, new photos, new promotions.</li></ul>\n<h2>We keep it going</h2>\n<p>You don\'t have time? That\'s normal, you run a business. We take care of your social media and keep your website and Google profile up to date, month after month.</p>\n<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}">Keep me visible <span aria-hidden="true">→</span></a></p>'),
 dict(slug='why-my-website-is-not-on-google', cat='SEO', title="Why Doesn't My Website Show Up on Google?", desc='You type your business name and someone else comes up. Here are the real reasons a website stays invisible on Google, and what changes it.', excerpt='You type your name and someone else shows up first. Here is why it happens, and what changes it.', pal=("#f4cc28","#202020","#ffffff"),
  body='<p>You type your business name into Google. Another company comes up. Then another. Yours is nowhere. It\'s frustrating, and it\'s more common than you think.</p>\n<h2>Google doesn\'t owe you a spot</h2>\n<p>Google says it plainly: it "doesn\'t guarantee that it will crawl, index, or serve your page" (<a href="https://developers.google.com/search/docs/fundamentals/how-search-works" target="_blank" rel="noopener">Google Search Central</a>). A website going live doesn\'t mean Google knows about it, understands it, or trusts it yet.</p>\n<h2>The usual reasons</h2>\n<ul><li><strong>Your site is new or was just rebuilt.</strong> Google has to discover the new pages and forget the old addresses.</li><li><strong>Your name is shared.</strong> If other businesses use a similar name, Google has to learn which one is yours and where you are.</li><li><strong>Google can\'t connect the dots.</strong> No Google Business Profile, social pages that don\'t link to your site, a site that never says clearly what you do and where.</li><li><strong>Nobody told Google.</strong> Without Search Console and a sitemap, you wait for Google to stumble on you.</li></ul>\n<h2>What we do</h2>\n<p>We connect everything: website, Google Business Profile, Search Console, social pages, clear titles and descriptions. Then we follow up until Google shows your site for your name.</p>\n<p>Nobody can honestly promise first place on Google, and we won\'t. What we promise is a site Google can find, read and connect to your business.</p>\n<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}">Make me visible <span aria-hidden="true">→</span></a></p>'),
 dict(slug='facebook-page-is-not-a-website', cat='Websites', title='A Facebook Page Is Not a Website', desc="A Facebook page is great for staying in touch. It doesn't replace a website. Here is why customers still look for your site.", excerpt='Your Facebook page is useful. But customers still look for your website before they trust you.', pal=("#f4cc28","#202020","#ffffff"),
  body='<p>A Facebook page is free, quick, and your customers are already there. So why pay for a website? Because Facebook is a borrowed space. Your website is your own storefront.</p>\n<h2>Customers check your website</h2>\n<p>In a survey of 1,201 Americans published in January 2026, 69% said a website is essential for a local business to be credible, and 39% said they had already skipped a business because it had no website. 58% often or always check a business\'s website to confirm what they saw on social media (<a href="https://www.dreamhost.com/blog/dreamhost-2026-local-business-trust-index/" target="_blank" rel="noopener">DreamHost, 2026</a>).</p>\n<h2>What Facebook doesn\'t do</h2>\n<ul><li>Your posts disappear in the feed after a few days.</li><li>Facebook decides who sees your page, and the rules change.</li><li>People who aren\'t on Facebook can\'t see much.</li><li>Google shows your website for searches like "plumber near me" much more readily than a social post.</li></ul>\n<h2>The best of both</h2>\n<p>Keep your Facebook page. We build the website it points to: your services, your hours, your photos, a clear way to reach you. Your page brings people in; your site convinces them.</p>\n<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}">Start my website <span aria-hidden="true">→</span></a></p>'),
 dict(slug='restaurant-online-menu-qr-code', cat='Restaurants', title='Restaurants: Your Menu Online and a QR Code', desc='Diners check the menu before choosing a restaurant. An online menu with a QR code helps them pick you, without replacing your paper menu.', excerpt="Diners look at the menu before they choose. If they can't find yours, they choose someone else.", pal=("#f4cc28","#202020","#ffffff"),
  body='<p>Before choosing a restaurant, people look at the menu. On their phone, on the couch, in the car. If yours isn\'t online, they read your neighbour\'s.</p>\n<h2>Diners read before they come</h2>\n<p>In a Toast survey of 850 American adults (2024), 25% always check a restaurant\'s menu before deciding where to eat, and 34% often do. 66% prefer menus with photos of the dishes (<a href="https://pos.toasttab.com/blog/on-the-line/qr-code-menu-insights" target="_blank" rel="noopener">Toast</a>).</p>\n<h2>QR code yes, paper menu too</h2>\n<p>The same survey found that 81% still prefer a physical menu at the table. So the QR code doesn\'t replace your menu: it adds to it. On the table, in the window, on your flyers, it opens your always up-to-date menu, with photos and in several languages.</p>\n<ul><li>A price changes? It\'s updated everywhere, no reprinting.</li><li>A dish runs out? It disappears in a minute.</li><li>Tourists? The menu in their language.</li></ul>\n<h2>We take care of it</h2>\n<p>We create your online menu, your QR codes for tables and window, and we connect it all to your website and your Google Business Profile.</p>\n<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}">I want my online menu <span aria-hidden="true">→</span></a></p>'),
 dict(slug='what-is-a-domain-name', cat='Websites', title='What Is a Domain Name, and Why Does It Matter?', desc='Your domain name is your address on the web, like web-u.com. Here is why it matters for your customers and your image.', excerpt="It's your address on the web. Short, clear and in your name, it tells customers they're in the right place.", pal=("#f4cc28","#202020","#ffffff"),
  body='<p>A domain name is your address on the web: web-u.com, yourbusiness.com. It\'s what people type to find you, and what appears on your cards, your truck, your emails.</p>\n<h2>Good names go fast</h2>\n<p>At the end of September 2026, there were 411.6 million registered domain names in the world, including 169.8 million .com (<a href="https://finviz.com/news/406991/dnibcom-reports-internet-has-4116-million-domain-name-registrations-at-the-end-of-the-third-quarter-of-2026" target="_blank" rel="noopener">Verisign, Q3 2026</a>). The short, simple name you want may already be taken. The sooner you reserve it, the better.</p>\n<h2>Why it matters</h2>\n<ul><li>A clear name is easy to remember and to say over the phone.</li><li>It looks serious: yourbusiness.com inspires more confidence than a long free address.</li><li>It gives you a professional email, like info@yourbusiness.com.</li><li>It stays the same even if your site changes.</li></ul>\n<h2>We handle it</h2>\n<p>Don\'t know what to choose? We suggest names, we reserve the right one, we connect it to your site and your email, and we take care of the renewal so it never expires by mistake.</p>\n<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}">Find my domain name <span aria-hidden="true">→</span></a></p>'),
 dict(slug='email-with-your-domain-name', cat='Websites', title='Does Your Email End in @gmail.com?', desc='info@yourbusiness.com or yourbusiness123@gmail.com? Here is why an email address with your domain name builds trust.', excerpt='info@yourbusiness.com or yourbusiness123@gmail.com? Your customers notice the difference.', pal=("#f4cc28","#202020","#ffffff"),
  body='<p>You send a quote. Your address: plumbingjoe1987@gmail.com. Your competitor\'s: info@joeplumbing.com. Who looks more established?</p>\n<h2>People look at the sender</h2>\n<p>In a survey of 6,000 adults in the US, UK, Germany, Australia and New Zealand (October 2026), 36% named the sender\'s full address or domain among the three things they rely on most to decide whether an email is genuine (<a href="https://www.digicert.com/resources/reports/2026-consumer-outlook-email-trust" target="_blank" rel="noopener">DigiCert, 2026</a>).</p>\n<h2>Why it matters</h2>\n<ul><li>Your name appears in every email you send: it\'s free advertising.</li><li>It\'s consistent with your website and your cards.</li><li>You can create addresses by role: info@, bookings@, invoices@.</li><li>If an employee leaves, the address stays with the business.</li></ul>\n<p>A professional address doesn\'t guarantee your emails avoid the spam folder: that also depends on how it is set up. That\'s exactly why we set it up properly.</p>\n<h2>We set it up</h2>\n<p>We create your addresses with your domain name, configure them properly and connect them to your phone and computer.</p>\n<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}">I want my professional email <span aria-hidden="true">→</span></a></p>'),
 dict(slug="why-your-google-business-profile-matters", cat="SEO", title="Your Google Business Profile Is Your Storefront",
  desc="Before they visit your website, customers see your Google Business Profile: hours, photos, reviews, directions. Here is why it matters.",
  excerpt="Before anyone visits your website, they see your Google Business Profile. Here is why it decides who gets the call.",
  pal=("#f4cc28","#202020","#ffffff"),
  body="""<p>Someone types "restaurant near me" or "dentist downtown". Before they ever see a website, Google shows them a map, a few businesses, their stars, hours and photos. That box is the Google Business Profile. For many customers, it <em>is</em> your storefront.</p>
<h2>Customers decide right there</h2>
<p>In 2026, 52% of American consumers started their latest search for a local business on Google Search (<a href="https://www.brightlocal.com/research/consumer-search-behavior-channels/" target="_blank" rel="noopener">BrightLocal, 2026</a>). And 97% of consumers read online reviews, with Google still the leading source: 71% use it for reviews (<a href="https://www.brightlocal.com/research/local-consumer-review-survey/" target="_blank" rel="noopener">BrightLocal Local Consumer Review Survey, 2026</a>).</p>
<p>In other words: your profile is often the first thing people see, and sometimes the only thing they see before they call, book or drive over.</p>
<h2>An empty profile sends customers elsewhere</h2>
<p>Missing hours, an old phone number, no photos, reviews nobody answers: the customer doesn't wait. They tap the next business on the list. A good profile has:</p>
<ul><li>your hours and phone number, always up to date;</li><li>real photos of your place and your products;</li><li>the right categories, so you show up for the right searches;</li><li>reviews that get a reply;</li><li>a link to your website, your menu or your booking page.</li></ul>
<h2>We take care of it</h2>
<p>We set up and optimize your Google Business Profile, connect it to your website and keep it up to date. You run your business; we keep your storefront clean.</p>
<p>Nobody can honestly promise first place on Google, and we won't. What we promise is a complete, accurate profile that gives you every chance.</p>
<p class="cta-row" style="justify-content:flex-start"><a class="btn btn-y" href="{page:estimator}?for=google">Order yours <span aria-hidden="true">→</span></a></p>"""),
 dict(slug="a-website-nobody-finds-is-useless", cat="SEO", title="A Website Nobody Finds Is Useless",
  desc="A beautiful website is not enough. If Google can't find it, your customers can't either. Here is why being found matters.",
  excerpt="A great site that nobody finds is a door in the middle of the desert. Here is why visibility on Google matters.",
  pal=("#f4cc28","#202020","#ffffff"),
  body="""<p>A beautiful website that nobody finds is a door in the middle of the desert. It's there. It's open. Nobody walks through it.</p>
<h2>Your customers start on Google</h2>
<p>In a 2026 survey of 1,227 American consumers, 52% started their most recent search for a local business on Google Search (<a href="https://www.brightlocal.com/research/consumer-search-behavior-channels/" target="_blank" rel="noopener">BrightLocal, 2026</a>). If your business doesn't show up there, those customers call someone else.</p>
<h2>A website alone is not enough</h2>
<p>Being found doesn't happen by itself. Google has to understand what you do, where you are and who you serve. For that, your site needs:</p>
<ul><li>a clear page for each service, in the words your customers actually type;</li><li>fast loading and a clean layout on phones;</li><li>a complete Google Business Profile, with your hours and photos;</li><li>a structure Google can read and index properly.</li></ul>
<p>Miss these and your site exists, but only for the people who already know your address.</p>
<h2>What we do</h2>
<p>We build your website and set it up to be found: SEO foundations, Google Business Profile, a fast site on phones. See our <a href="{svc:seo-google-visibility}">SEO and Google visibility</a> service.</p>
<p>Nobody can honestly promise first place on Google, and we won't. What we promise is a site built to be found.</p>
<p><a href="{page:estimator}">Start your project</a>: 5 questions, 30 seconds.</p>"""),
  dict(slug="how-much-does-a-professional-website-cost", cat="Websites", title="How Much Does a Professional Website Cost?",
  desc="What really drives the cost of a professional website: scope, design, features, content and maintenance, and how to plan your budget.",
  excerpt="Website prices vary enormously. Here is what actually drives the cost, so you can plan with confidence.",
  pal=("#f4cc28","#202020","#ffffff"),
  body="""<p>"How much does a website cost?" is the first question most business owners ask, and the honest answer is: it depends on what the website needs to do. Two sites that look similar can require very different amounts of work behind the scenes. This guide explains the factors that drive the cost, so you can compare quotes and plan your budget with confidence.</p>
<h2>1. Scope: how many pages and templates?</h2>
<p>A focused one-page site is very different from a corporate site with dozens of pages. What matters most is the number of unique <em>templates</em>: a home page, a service page, a blog article and a contact page each need their own design and development.</p>
<h2>2. Design: template or custom?</h2>
<p>A pre-made template is quicker to set up but looks like many other sites. A custom design is created for your brand and your customers, which takes more time but makes you stand out. Our <a href="{svc:website-design-development}">website design service</a> is always custom.</p>
<h2>3. Features and integrations</h2>
<p>Each feature adds work: online booking, a store, member accounts, multilingual content, CRM connections or an AI assistant. Some are quick to integrate; others require custom development.</p>
<ul><li>Contact and quote forms</li><li>Online payments and e-commerce</li><li>Booking and scheduling</li><li>Multiple languages</li><li>Connections to your CRM or other tools</li></ul>
<h2>4. Content</h2>
<p>Text, photos and videos are often underestimated. Will you provide them, or do you need copywriting, translation or photography direction? Good content is what convinces visitors, so it deserves a place in the budget.</p>
<h2>5. Ongoing costs</h2>
<p>Beyond the initial build, plan for a domain name, hosting, possible software licences and <a href="{svc:maintenance-support}">maintenance</a>. A website that is not updated becomes slow and vulnerable over time.</p>
<div class="box"><p><strong>Tip:</strong> when comparing quotes, check that each one includes the same pages, features, content work and post-launch support.</p></div>
<h2>How to get an accurate estimate</h2>
<p>The fastest way to get a reliable number is to describe your project clearly. Our <a href="{page:estimator}">project estimator</a> walks you through the key questions in a few minutes and gives our team everything needed to prepare a tailored quote.</p>"""),
 dict(slug="why-your-business-needs-a-website", cat="Strategy", title="Why Your Business Needs a Website",
  desc="Social media is not enough. Discover why a professional website is still the foundation of every business's online presence.",
  excerpt="Social media profiles are rented space. Your website is the one place online you truly own.",
  pal=("#5ab8ff","#202020","#ffffff"),
  body="""<p>Many small businesses start online with a social media page and wonder whether a website is still necessary. It is. Social platforms are useful for reach, but your website is the only place online that you fully control.</p>
<h2>Customers look for you before they buy</h2>
<p>Before calling, visiting or ordering, most people search online. If they cannot find a clear, professional website, they may choose a competitor who looks more established.</p>
<h2>You own your website</h2>
<p>Social media algorithms and rules change constantly. Your website, your domain and your customer list remain yours, whatever happens on other platforms.</p>
<h2>It works while you are busy</h2>
<p>A good website answers common questions, shows your services and prices policy, takes bookings and collects enquiries at any hour. That is time saved for you and your team.</p>
<h2>It makes you visible on Google</h2>
<p>A well-structured site helps you appear in search results and, combined with a <a href="{svc:seo-google-visibility}">Google Business Profile</a>, on the map when people search nearby.</p>
<h2>It builds trust</h2>
<p>Clear information, a professional design and easy contact options reassure visitors that your business is real and reliable.</p>
<div class="box"><p>Ready to take the first step? See how we approach <a href="{ind:small-business}">websites for small businesses</a>.</p></div>"""),
 dict(slug="shopify-vs-woocommerce", cat="E-commerce", title="Shopify vs WooCommerce: Which Is Right for You?",
  desc="A clear comparison of Shopify and WooCommerce: ease of use, flexibility, hosting, costs and which businesses each platform suits best.",
  excerpt="Two of the most popular ways to sell online, compared side by side.",
  pal=("#3dd6a0","#202020","#ffffff"),
  body="""<p>Shopify and WooCommerce are two of the most popular ways to build an online store. Both can power a successful business; the right choice depends on how you want to work.</p>
<h2>Shopify: all-in-one and quick to launch</h2>
<p>Shopify is a hosted platform. Hosting, security and updates are handled for you, and the admin is designed to be simple. It is a strong choice when you want to launch quickly and focus on selling.</p>
<ul><li>Hosting and security included</li><li>Large app ecosystem</li><li>Monthly subscription and transaction-related fees depending on your plan and payment setup</li></ul>
<h2>WooCommerce: flexible and open</h2>
<p>WooCommerce is a free plugin for WordPress. You choose your hosting and have more control over the code and data. It suits businesses that want deep customization or already use WordPress for content.</p>
<ul><li>High flexibility and control</li><li>Strong for content plus commerce</li><li>You (or your agency) manage hosting, updates and security</li></ul>
<h2>Which one should you choose?</h2>
<p>Choose Shopify if you value simplicity and speed. Choose WooCommerce if you need flexibility or a content-rich site. For very specific needs, a <a href="{svc:custom-web-development}">custom platform</a> may be the better route.</p>
<div class="box"><p>Not sure? Our <a href="{svc:ecommerce-development}">e-commerce team</a> can recommend a platform after looking at your catalogue and growth plans.</p></div>"""),
 dict(slug="how-to-start-selling-online", cat="E-commerce", title="How to Start Selling Online",
  desc="A step-by-step guide to start selling online: choosing products, platform, payments, shipping and your first marketing actions.",
  excerpt="From your first product to your first order: a practical roadmap.",
  pal=("#ff7a59","#202020","#ffffff"),
  body="""<p>Selling online can open your business to customers far beyond your street or city. Here is a practical roadmap to go from idea to first order.</p>
<h2>1. Start with the right products</h2>
<p>Begin with products that sell well already, ship easily and can be described clearly with photos. You can expand the catalogue later.</p>
<h2>2. Choose your platform</h2>
<p>Hosted platforms like Shopify are fast to launch; WooCommerce offers more flexibility. Read our <a href="{blog:shopify-vs-woocommerce}">Shopify vs WooCommerce comparison</a>.</p>
<h2>3. Set up payments and shipping</h2>
<p>Offer payment methods your customers trust, define shipping zones and rates, and write clear return policies.</p>
<h2>4. Create product pages that sell</h2>
<p>Good photos, honest descriptions, sizes or specifications, and visible delivery information answer questions before customers have to ask.</p>
<h2>5. Bring in your first customers</h2>
<p>Tell your existing customers, use social media, optimize product pages for search and consider targeted ads once your store is ready.</p>
<div class="box"><p>Want a store built for you? Discover our <a href="{svc:ecommerce-development}">e-commerce development</a> service or <a href="{page:estimator}">describe your project</a>.</p></div>"""),
 dict(slug="how-to-improve-your-google-visibility", cat="SEO", title="How to Improve Your Google Visibility",
  desc="Practical steps to improve your Google visibility: Google Business Profile, technical SEO, useful content and local signals.",
  excerpt="Simple, proven steps to help customers find you on Google.",
  pal=("#b9a6ff","#202020","#ffffff"),
  body="""<p>Appearing on Google when customers search for what you offer is one of the most valuable things a business can achieve online. These steps help any business improve its visibility.</p>
<h2>Claim and complete your Google Business Profile</h2>
<p>For local businesses, this is the fastest win. Add accurate hours, categories, photos, services and respond to reviews.</p>
<h2>Make your website fast and mobile-friendly</h2>
<p>Google favours pages that load quickly and work well on phones. Compress images, remove unnecessary scripts and use a responsive design.</p>
<h2>Use the words your customers use</h2>
<p>Research how people search for your services and use those terms naturally in page titles, headings and content.</p>
<h2>Create genuinely useful content</h2>
<p>Answer the questions your customers ask: guides, FAQs and clear service pages help both visitors and search engines.</p>
<h2>Set up Search Console</h2>
<p>Google Search Console shows which searches bring visitors and flags technical issues to fix.</p>
<div class="box"><p>Want expert help? See our <a href="{svc:seo-google-visibility}">SEO & Google visibility service</a>.</p></div>"""),
 dict(slug="website-redesign-when-is-it-time", cat="Websites", title="Website Redesign: When Is It Time?",
  desc="Seven signs your website needs a redesign, and how to redesign without losing your Google rankings.",
  excerpt="Seven signs your website is holding your business back.",
  pal=("#202020","#f4cc28","#202020"),
  body="""<p>Websites age faster than most businesses realize. Here are clear signs it is time for a redesign, and how to do it safely.</p>
<h2>Seven signs you need a redesign</h2>
<ul><li>The site is hard to use on a phone</li><li>Pages load slowly</li><li>The design no longer reflects your business</li><li>Updating content is difficult or impossible without help</li><li>Visitors do not contact you or buy</li><li>Your services or brand have changed</li><li>The platform is outdated or no longer supported</li></ul>
<h2>Redesign without losing rankings</h2>
<p>A redesign should protect what already works. Map every important old page to a new one, set up redirects, keep valuable content and check Search Console after launch.</p>
<h2>Start with an audit</h2>
<p>Review analytics, user feedback and SEO data before designing. You will know what to keep, what to improve and what to remove.</p>
<div class="box"><p>Our <a href="{svc:website-redesign}">website redesign service</a> covers audit, design, rebuild and migration.</p></div>"""),
 dict(slug="how-ai-can-transform-your-business", cat="AI", title="How AI Can Transform Your Business",
  desc="Practical ways small and large businesses use AI today: assistants, chatbots, lead qualification and workflow automation.",
  excerpt="Practical, realistic ways to put AI to work in your business today.",
  pal=("#5ab8ff","#ffffff","#202020"),
  body="""<p>Artificial intelligence is no longer reserved for large tech companies. Businesses of every size can use it today to save time and serve customers better, provided it is applied to the right tasks.</p>
<h2>Answer customers faster</h2>
<p>An AI assistant on your website can answer common questions about services, hours or orders at any time, and pass complex requests to your team.</p>
<h2>Qualify and follow up on leads</h2>
<p>Automations can sort incoming enquiries, add them to your CRM and send timely follow-ups so no opportunity is forgotten.</p>
<h2>Remove repetitive tasks</h2>
<p>Copying data between tools, preparing documents or sending reminders can run automatically.</p>
<h2>Start small and measure</h2>
<p>Pick one process that takes time every week, automate it, measure the time saved, then expand.</p>
<div class="box"><p>Explore our <a href="{svc:ai-automation}">AI & automation service</a>.</p></div>"""),
 dict(slug="how-to-convert-website-visitors-into-customers", cat="Conversion", title="How to Convert Website Visitors Into Customers",
  desc="Proven conversion techniques: clear value proposition, strong calls to action, trust signals, simple forms and fast pages.",
  excerpt="Traffic is only half the job. Here is how to turn visits into enquiries and sales.",
  pal=("#f4cc28","#202020","#ffffff"),
  body="""<p>Getting visitors to your website is only half the job. The other half is turning them into enquiries, bookings and sales. These principles make a measurable difference.</p>
<h2>Say clearly what you do, for whom</h2>
<p>Visitors should understand your offer within seconds of landing on your page. Use a clear headline and supporting sentence.</p>
<h2>Give one obvious next step</h2>
<p>Every page should have a clear call to action: request a quote, book a call, buy now. Make the button visible and the wording specific.</p>
<h2>Show trust signals</h2>
<p>Real reviews, certifications, guarantees and clear contact information reassure visitors. Only use genuine ones.</p>
<h2>Keep forms short</h2>
<p>Ask only for what you need. Every extra field reduces the number of people who complete the form.</p>
<h2>Make it fast</h2>
<p>Slow pages lose visitors before they even see your offer.</p>
<div class="box"><p>We design every <a href="{svc:website-design-development}">website</a> around conversion. <a href="{page:estimator}">Start your project</a>.</p></div>"""),
]
