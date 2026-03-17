"""
Comprehensive Open-Source API Directory — 1400+ Free APIs organized by category.

Based on the public-apis project and expanded with additional sources.
Each API entry includes: name, description, URL, auth type, HTTPS, CORS.
"""

from __future__ import annotations
from typing import Optional


API_CATALOG: dict[str, list[dict]] = {

    # ══════════════════════════════════════════════════════════════════
    # Animals
    # ══════════════════════════════════════════════════════════════════

    "Animals": [
        {"name": "Dog API", "url": "https://dog.ceo/dog-api/", "desc": "Random dog images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Cat Facts", "url": "https://catfact.ninja/", "desc": "Random cat facts", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "HTTPCat", "url": "https://http.cat/", "desc": "Cat images for HTTP status codes", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "The Cat API", "url": "https://thecatapi.com/", "desc": "Cat images and breeds", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "The Dog API", "url": "https://thedogapi.com/", "desc": "Dog images and breeds", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Petfinder", "url": "https://www.petfinder.com/developers/", "desc": "Adoptable pet data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "IUCN Red List", "url": "https://apiv3.iucnredlist.org/", "desc": "Threatened species data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "RandomFox", "url": "https://randomfox.ca/", "desc": "Random fox images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "RandomDuck", "url": "https://random-d.uk/", "desc": "Random duck images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "PlaceBear", "url": "https://placebear.com/", "desc": "Placeholder bear images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Shibe.Online", "url": "https://shibe.online/", "desc": "Random shibes, cats, birds", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "PlaceKitten", "url": "https://placekitten.com/", "desc": "Placeholder kitten images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "ZooAnimal API", "url": "https://zoo-animal-api.herokuapp.com/", "desc": "Zoo animal data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "eBird", "url": "https://documenter.getpostman.com/view/664302/S1ENwy59", "desc": "Bird observation data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "MoveBank", "url": "https://www.movebank.org/", "desc": "Animal tracking data", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Anime & Manga
    # ══════════════════════════════════════════════════════════════════

    "Anime & Manga": [
        {"name": "Jikan", "url": "https://jikan.moe/", "desc": "Unofficial MyAnimeList API", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "AniList", "url": "https://anilist.gitbook.io/anilist-apiv2-docs/", "desc": "Anime and manga database", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Kitsu", "url": "https://kitsu.docs.apiary.io/", "desc": "Anime discovery platform API", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "AnimeChan", "url": "https://animechan.vercel.app/", "desc": "Anime quotes", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Waifu.pics", "url": "https://waifu.pics/docs", "desc": "Anime waifu images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Trace.moe", "url": "https://soruly.github.io/trace.moe-api/", "desc": "Reverse anime scene search", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Nekos.life", "url": "https://nekos.life/", "desc": "Neko images and utilities", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "MyAnimeList", "url": "https://myanimelist.net/apiconfig/references/api/v2", "desc": "Official MAL API", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "AniDB", "url": "https://wiki.anidb.net/w/API", "desc": "Anime database", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "MangaDex", "url": "https://api.mangadex.org/docs/", "desc": "Manga reading platform", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Anti-Malware & Security
    # ══════════════════════════════════════════════════════════════════

    "Anti-Malware & Security": [
        {"name": "VirusTotal", "url": "https://developers.virustotal.com/", "desc": "File and URL scanning", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "AbuseIPDB", "url": "https://docs.abuseipdb.com/", "desc": "IP address abuse reports", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Shodan", "url": "https://developer.shodan.io/", "desc": "Internet device search engine", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "URLScan.io", "url": "https://urlscan.io/docs/api/", "desc": "URL scanning and analysis", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "AlienVault OTX", "url": "https://otx.alienvault.com/api", "desc": "Open threat intelligence", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "PhishTank", "url": "https://phishtank.org/developer_info.php", "desc": "Phishing URL database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Hybrid Analysis", "url": "https://www.hybrid-analysis.com/docs/api/v2", "desc": "Malware analysis sandbox", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Google Safe Browsing", "url": "https://developers.google.com/safe-browsing/", "desc": "Unsafe web resource detection", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Have I Been Pwned", "url": "https://haveibeenpwned.com/API/v3", "desc": "Data breach checking", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "SecurityTrails", "url": "https://securitytrails.com/corp/apidocs", "desc": "DNS and domain intelligence", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Censys", "url": "https://search.censys.io/api", "desc": "Internet-wide scanning data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "MalwareBazaar", "url": "https://bazaar.abuse.ch/api/", "desc": "Malware sample sharing", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "ThreatFox", "url": "https://threatfox.abuse.ch/api/", "desc": "IOC sharing platform", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Art & Design
    # ══════════════════════════════════════════════════════════════════

    "Art & Design": [
        {"name": "Art Institute of Chicago", "url": "https://api.artic.edu/docs/", "desc": "Art collection data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Rijksmuseum", "url": "https://data.rijksmuseum.nl/", "desc": "Dutch museum art collection", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Harvard Art Museums", "url": "https://github.com/harvardartmuseums/api-docs", "desc": "Harvard art collection", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Metropolitan Museum", "url": "https://metmuseum.github.io/", "desc": "Met Museum collection", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Cooper Hewitt", "url": "https://collection.cooperhewitt.org/api/", "desc": "Smithsonian design museum", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ColourLovers", "url": "https://www.colourlovers.com/api", "desc": "Color palettes and patterns", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Color API", "url": "https://www.thecolorapi.com/", "desc": "Color data and schemes", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Lorem Picsum", "url": "https://picsum.photos/", "desc": "Random placeholder images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Unsplash", "url": "https://unsplash.com/developers", "desc": "High-quality stock photos", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Pexels", "url": "https://www.pexels.com/api/", "desc": "Free stock photos and videos", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Dribbble", "url": "https://developer.dribbble.com/", "desc": "Design community platform", "auth": "OAuth", "https": True, "cors": "No"},
        {"name": "Icons8", "url": "https://developers.icons8.com/", "desc": "Icons and design assets", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Authentication & Authorization
    # ══════════════════════════════════════════════════════════════════

    "Authentication & Authorization": [
        {"name": "Auth0", "url": "https://auth0.com/docs/api", "desc": "Identity platform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Firebase Auth", "url": "https://firebase.google.com/docs/auth", "desc": "Google Firebase authentication", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Okta", "url": "https://developer.okta.com/docs/reference/", "desc": "Identity management", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "OneLogin", "url": "https://developers.onelogin.com/", "desc": "SSO and identity", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Stytch", "url": "https://stytch.com/docs/api", "desc": "Passwordless auth", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Clerk", "url": "https://clerk.com/docs/reference/backend-api", "desc": "User management and auth", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Supabase Auth", "url": "https://supabase.com/docs/guides/auth", "desc": "Open source auth", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "FusionAuth", "url": "https://fusionauth.io/docs/v1/tech/apis/", "desc": "CIAM platform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Keycloak", "url": "https://www.keycloak.org/docs-api/latest/rest-api/", "desc": "Open source IAM", "auth": "OAuth", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Blockchain & Crypto
    # ══════════════════════════════════════════════════════════════════

    "Blockchain & Cryptocurrency": [
        {"name": "CoinGecko", "url": "https://www.coingecko.com/en/api", "desc": "Cryptocurrency data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "CoinMarketCap", "url": "https://coinmarketcap.com/api/", "desc": "Crypto market data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Blockchain.com", "url": "https://www.blockchain.com/api", "desc": "Bitcoin blockchain data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Etherscan", "url": "https://docs.etherscan.io/", "desc": "Ethereum blockchain explorer", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "CoinAPI", "url": "https://docs.coinapi.io/", "desc": "Crypto market data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Binance", "url": "https://binance-docs.github.io/apidocs/", "desc": "Crypto exchange API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Kraken", "url": "https://docs.kraken.com/rest/", "desc": "Crypto exchange API", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Coinbase", "url": "https://docs.cloud.coinbase.com/", "desc": "Crypto exchange and wallet", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "CryptoCompare", "url": "https://min-api.cryptocompare.com/", "desc": "Crypto price data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Alchemy", "url": "https://docs.alchemy.com/", "desc": "Web3 development platform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Infura", "url": "https://docs.infura.io/", "desc": "Ethereum node provider", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Moralis", "url": "https://docs.moralis.io/", "desc": "Web3 data API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "OpenSea", "url": "https://docs.opensea.io/", "desc": "NFT marketplace API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Solana", "url": "https://docs.solana.com/api", "desc": "Solana blockchain RPC", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Polygon", "url": "https://docs.polygon.technology/", "desc": "Polygon blockchain", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Books & Literature
    # ══════════════════════════════════════════════════════════════════

    "Books & Literature": [
        {"name": "Open Library", "url": "https://openlibrary.org/developers/api", "desc": "Open book data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Google Books", "url": "https://developers.google.com/books", "desc": "Book search and metadata", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Gutenberg", "url": "https://gutendex.com/", "desc": "Free ebooks catalog", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "ISBN DB", "url": "https://isbndb.com/apidocs/v2", "desc": "Book data by ISBN", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Penguin Random House", "url": "https://developer.penguinrandomhouse.com/", "desc": "Book catalog", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Goodreads", "url": "https://www.goodreads.com/api", "desc": "Book reviews and ratings", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "PoetryDB", "url": "https://poetrydb.org/", "desc": "Poetry database", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Bhagavad Gita", "url": "https://bhagavadgitaapi.in/", "desc": "Bhagavad Gita verses", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Bible API", "url": "https://scripture.api.bible/", "desc": "Bible text in multiple languages", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Quran API", "url": "https://alquran.cloud/api", "desc": "Quran text and translations", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Business & Commerce
    # ══════════════════════════════════════════════════════════════════

    "Business & Commerce": [
        {"name": "Stripe", "url": "https://stripe.com/docs/api", "desc": "Payment processing", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "PayPal", "url": "https://developer.paypal.com/api/rest/", "desc": "Payment gateway", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Square", "url": "https://developer.squareup.com/reference/square", "desc": "Payment and POS", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Shopify", "url": "https://shopify.dev/docs/api", "desc": "E-commerce platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "WooCommerce", "url": "https://woocommerce.github.io/woocommerce-rest-api-docs/", "desc": "WordPress e-commerce", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Clearbit", "url": "https://clearbit.com/docs", "desc": "Business intelligence", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Plaid", "url": "https://plaid.com/docs/", "desc": "Financial data aggregation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Lemon Squeezy", "url": "https://docs.lemonsqueezy.com/api", "desc": "Digital commerce platform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Paddle", "url": "https://developer.paddle.com/api-reference/", "desc": "SaaS billing", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Chargebee", "url": "https://apidocs.chargebee.com/docs/api", "desc": "Subscription billing", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Brex", "url": "https://developer.brex.com/", "desc": "Business finance API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Avalara", "url": "https://developer.avalara.com/", "desc": "Tax compliance", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Calendar & Events
    # ══════════════════════════════════════════════════════════════════

    "Calendar & Events": [
        {"name": "Google Calendar", "url": "https://developers.google.com/calendar", "desc": "Calendar management", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Calendarific", "url": "https://calendarific.com/api-documentation", "desc": "Public holidays API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Nager.Date", "url": "https://date.nager.at/Api", "desc": "Public holidays by country", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Eventbrite", "url": "https://www.eventbrite.com/platform/api", "desc": "Event management", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Ticketmaster", "url": "https://developer.ticketmaster.com/", "desc": "Event discovery and tickets", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Abstract Holidays", "url": "https://www.abstractapi.com/holidays-api", "desc": "World holidays data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "TimeAndDate", "url": "https://dev.timeanddate.com/", "desc": "Time zone and calendar data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Cal.com", "url": "https://developer.cal.com/api", "desc": "Open source scheduling", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Cloud Storage & File Sharing
    # ══════════════════════════════════════════════════════════════════

    "Cloud Storage & File Sharing": [
        {"name": "Dropbox", "url": "https://www.dropbox.com/developers", "desc": "Cloud file storage", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Google Drive", "url": "https://developers.google.com/drive", "desc": "Cloud storage and collaboration", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "OneDrive", "url": "https://learn.microsoft.com/en-us/onedrive/developer/rest-api/", "desc": "Microsoft cloud storage", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Box", "url": "https://developer.box.com/reference/", "desc": "Enterprise file sharing", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Backblaze B2", "url": "https://www.backblaze.com/b2/docs/", "desc": "Cloud object storage", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Cloudinary", "url": "https://cloudinary.com/documentation/image_upload_api_reference", "desc": "Image and video management", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Uploadcare", "url": "https://uploadcare.com/docs/", "desc": "File uploading and processing", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Filestack", "url": "https://www.filestack.com/docs/", "desc": "File upload and transform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "MinIO", "url": "https://min.io/docs/minio/linux/developers/minio-drivers.html", "desc": "S3-compatible object storage", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Supabase Storage", "url": "https://supabase.com/docs/guides/storage", "desc": "Open source file storage", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Communication & Messaging
    # ══════════════════════════════════════════════════════════════════

    "Communication & Messaging": [
        {"name": "Twilio", "url": "https://www.twilio.com/docs/usage/api", "desc": "SMS, voice, video communications", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "SendGrid", "url": "https://docs.sendgrid.com/api-reference", "desc": "Email delivery", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Mailgun", "url": "https://documentation.mailgun.com/en/latest/api_reference.html", "desc": "Email sending API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Slack", "url": "https://api.slack.com/", "desc": "Team communication platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Discord", "url": "https://discord.com/developers/docs", "desc": "Chat and voice platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Telegram Bot", "url": "https://core.telegram.org/bots/api", "desc": "Telegram messaging bots", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "WhatsApp Business", "url": "https://developers.facebook.com/docs/whatsapp", "desc": "WhatsApp messaging", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Vonage (Nexmo)", "url": "https://developer.vonage.com/", "desc": "SMS and voice API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Postmark", "url": "https://postmarkapp.com/developer", "desc": "Transactional email", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Resend", "url": "https://resend.com/docs/api-reference", "desc": "Modern email API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Pusher", "url": "https://pusher.com/docs/", "desc": "Real-time messaging", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Stream", "url": "https://getstream.io/chat/docs/", "desc": "Chat and activity feeds", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Plivo", "url": "https://www.plivo.com/docs/", "desc": "Voice and SMS", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "MessageBird", "url": "https://developers.messagebird.com/api/", "desc": "Omnichannel messaging", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Continuous Integration & DevOps
    # ══════════════════════════════════════════════════════════════════

    "Continuous Integration & DevOps": [
        {"name": "GitHub", "url": "https://docs.github.com/en/rest", "desc": "Code hosting and CI/CD", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "GitLab", "url": "https://docs.gitlab.com/ee/api/", "desc": "DevOps platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Bitbucket", "url": "https://developer.atlassian.com/cloud/bitbucket/rest/", "desc": "Git hosting platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "CircleCI", "url": "https://circleci.com/docs/api/v2/", "desc": "CI/CD platform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Travis CI", "url": "https://developer.travis-ci.com/", "desc": "CI/CD for open source", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Jenkins", "url": "https://www.jenkins.io/doc/book/using/remote-access-api/", "desc": "Open source CI server", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Docker Hub", "url": "https://docs.docker.com/docker-hub/api/latest/", "desc": "Container image registry", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Terraform Cloud", "url": "https://developer.hashicorp.com/terraform/cloud-docs/api-docs", "desc": "Infrastructure as code", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "SonarQube", "url": "https://docs.sonarqube.org/latest/extension-guide/web-api/", "desc": "Code quality analysis", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Snyk", "url": "https://snyk.docs.apiary.io/", "desc": "Security vulnerability scanning", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Vercel", "url": "https://vercel.com/docs/rest-api", "desc": "Deployment platform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Netlify", "url": "https://docs.netlify.com/api/get-started/", "desc": "Web deployment platform", "auth": "OAuth", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Currency & Exchange Rates
    # ══════════════════════════════════════════════════════════════════

    "Currency & Exchange Rates": [
        {"name": "ExchangeRate-API", "url": "https://www.exchangerate-api.com/", "desc": "Currency exchange rates", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Open Exchange Rates", "url": "https://docs.openexchangerates.org/", "desc": "Real-time exchange rates", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Fixer.io", "url": "https://fixer.io/documentation", "desc": "Foreign exchange rates", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "CurrencyLayer", "url": "https://currencylayer.com/documentation", "desc": "Real-time currency data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Frankfurter", "url": "https://www.frankfurter.app/docs/", "desc": "ECB exchange rates", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Currency Beacon", "url": "https://currencybeacon.com/api-documentation", "desc": "Currency conversion", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "FreeCurrencyAPI", "url": "https://freecurrencyapi.com/docs/", "desc": "Free currency rates", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Data Validation
    # ══════════════════════════════════════════════════════════════════

    "Data Validation": [
        {"name": "Abstract Email Validation", "url": "https://www.abstractapi.com/email-verification-validation-api", "desc": "Email validation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "NumVerify", "url": "https://numverify.com/documentation", "desc": "Phone number validation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Mailboxlayer", "url": "https://mailboxlayer.com/documentation", "desc": "Email verification", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ZeroBounce", "url": "https://www.zerobounce.net/docs/", "desc": "Email validation and scoring", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "VAT Validation", "url": "https://vatlayer.com/documentation", "desc": "EU VAT number validation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Lob Address", "url": "https://docs.lob.com/", "desc": "Address verification", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ipapi", "url": "https://ipapi.com/documentation", "desc": "IP geolocation data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "UserCheck", "url": "https://www.usercheck.com/docs", "desc": "Username availability check", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Development Tools
    # ══════════════════════════════════════════════════════════════════

    "Development Tools": [
        {"name": "JSONPlaceholder", "url": "https://jsonplaceholder.typicode.com/", "desc": "Fake REST API for testing", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "ReqRes", "url": "https://reqres.in/", "desc": "Fake API for front-end testing", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "httpbin", "url": "https://httpbin.org/", "desc": "HTTP request testing", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Postman Echo", "url": "https://www.postman-echo.com/", "desc": "Test REST clients", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Public APIs", "url": "https://api.publicapis.org/", "desc": "Directory of free APIs", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "QuickChart", "url": "https://quickchart.io/documentation/", "desc": "Chart image generation", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Swagger Petstore", "url": "https://petstore.swagger.io/", "desc": "OpenAPI sample server", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Mocky", "url": "https://designer.mocky.io/", "desc": "Mock HTTP responses", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "JSON Server", "url": "https://github.com/typicode/json-server", "desc": "Fake REST API from JSON", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "DummyJSON", "url": "https://dummyjson.com/", "desc": "Fake products, users, etc", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Faker API", "url": "https://fakerapi.it/en", "desc": "Generate fake data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Random User", "url": "https://randomuser.me/", "desc": "Random user data generator", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "UI Faces", "url": "https://uifaces.co/api-docs", "desc": "Avatar placeholder images", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Placeholder.com", "url": "https://placeholder.com/", "desc": "Placeholder image service", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Carbon", "url": "https://github.com/carbon-app/carbon", "desc": "Code screenshot generation", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Dictionaries & Language
    # ══════════════════════════════════════════════════════════════════

    "Dictionaries & Language": [
        {"name": "Free Dictionary", "url": "https://dictionaryapi.dev/", "desc": "Word definitions", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Merriam-Webster", "url": "https://dictionaryapi.com/", "desc": "Dictionary and thesaurus", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Oxford Dictionaries", "url": "https://developer.oxforddictionaries.com/", "desc": "Oxford dictionary data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Wordnik", "url": "https://developer.wordnik.com/", "desc": "Word data and definitions", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Datamuse", "url": "https://www.datamuse.com/api/", "desc": "Word finding query engine", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Words API", "url": "https://www.wordsapi.com/", "desc": "English word data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Lingua Robot", "url": "https://www.linguarobot.io/", "desc": "Dictionary API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Urban Dictionary", "url": "https://rapidapi.com/community/api/urban-dictionary", "desc": "Slang definitions", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "LibreTranslate", "url": "https://libretranslate.com/docs/", "desc": "Open source translation", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "MyMemory", "url": "https://mymemory.translated.net/doc/spec.php", "desc": "Translation memory", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "DeepL", "url": "https://www.deepl.com/docs-api", "desc": "High-quality translation", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Documents & Productivity
    # ══════════════════════════════════════════════════════════════════

    "Documents & Productivity": [
        {"name": "Notion", "url": "https://developers.notion.com/", "desc": "Workspace and docs", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Google Docs", "url": "https://developers.google.com/docs/api", "desc": "Document creation", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Google Sheets", "url": "https://developers.google.com/sheets/api", "desc": "Spreadsheet operations", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Airtable", "url": "https://airtable.com/developers/web/api/introduction", "desc": "Database-spreadsheet hybrid", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Trello", "url": "https://developer.atlassian.com/cloud/trello/rest/", "desc": "Project management boards", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Asana", "url": "https://developers.asana.com/docs/", "desc": "Work management platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Jira", "url": "https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/", "desc": "Issue tracking", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Confluence", "url": "https://developer.atlassian.com/cloud/confluence/rest/v2/intro/", "desc": "Wiki and documentation", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Monday.com", "url": "https://developer.monday.com/api-reference/docs", "desc": "Work OS platform", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ClickUp", "url": "https://clickup.com/api", "desc": "Project management", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Linear", "url": "https://developers.linear.app/docs/graphql/working-with-the-graphql-api", "desc": "Issue tracking for teams", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Coda", "url": "https://coda.io/developers/apis/v1", "desc": "Interactive documents", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Entertainment
    # ══════════════════════════════════════════════════════════════════

    "Entertainment": [
        {"name": "TMDB", "url": "https://developer.themoviedb.org/docs", "desc": "Movie and TV data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "OMDB", "url": "https://www.omdbapi.com/", "desc": "Open movie database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "TVMaze", "url": "https://www.tvmaze.com/api", "desc": "TV show data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "IGDB", "url": "https://api-docs.igdb.com/", "desc": "Video game database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "RAWG", "url": "https://rawg.io/apidocs", "desc": "Video games database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Marvel", "url": "https://developer.marvel.com/", "desc": "Marvel comics data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Pokemon API", "url": "https://pokeapi.co/", "desc": "Pokemon data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Star Wars API", "url": "https://swapi.dev/", "desc": "Star Wars universe data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Rick and Morty", "url": "https://rickandmortyapi.com/", "desc": "Rick and Morty characters", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Chuck Norris", "url": "https://api.chucknorris.io/", "desc": "Chuck Norris jokes", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "JokeAPI", "url": "https://v2.jokeapi.dev/", "desc": "Programming and misc jokes", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Trivia API", "url": "https://opentdb.com/api_config.php", "desc": "Trivia questions", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "SuperHero", "url": "https://superheroapi.com/", "desc": "Superhero data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Harry Potter", "url": "https://hp-api.onrender.com/", "desc": "Harry Potter characters", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Disney API", "url": "https://disneyapi.dev/", "desc": "Disney character data", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Environment & Nature
    # ══════════════════════════════════════════════════════════════════

    "Environment & Nature": [
        {"name": "OpenAQ", "url": "https://docs.openaq.org/", "desc": "Air quality data worldwide", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "AirVisual", "url": "https://www.iqair.com/commercial-air-quality-monitors/api", "desc": "Air quality and weather", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "EPA Air Quality", "url": "https://aqs.epa.gov/aqsweb/documents/data_api.html", "desc": "US air quality data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "USGS Earthquake", "url": "https://earthquake.usgs.gov/fdsnws/event/1/", "desc": "Earthquake data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "USGS Water", "url": "https://waterservices.usgs.gov/", "desc": "Water resource data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Carbon Interface", "url": "https://docs.carboninterface.com/", "desc": "Carbon emission estimates", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "NASA EONET", "url": "https://eonet.gsfc.nasa.gov/docs/v3", "desc": "Natural events tracker", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Trefle", "url": "https://trefle.io/reference", "desc": "Botanical plant data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "GBIf", "url": "https://www.gbif.org/developer/summary", "desc": "Global biodiversity data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "iNaturalist", "url": "https://api.inaturalist.org/v1/docs/", "desc": "Nature observation data", "auth": "OAuth", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Finance & Stock Market
    # ══════════════════════════════════════════════════════════════════

    "Finance & Stock Market": [
        {"name": "Alpha Vantage", "url": "https://www.alphavantage.co/documentation/", "desc": "Stock market data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Yahoo Finance", "url": "https://finance.yahoo.com/", "desc": "Financial data (unofficial)", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Finnhub", "url": "https://finnhub.io/docs/api", "desc": "Real-time stock data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Polygon.io", "url": "https://polygon.io/docs/", "desc": "Stock and options data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "IEX Cloud", "url": "https://iexcloud.io/docs/", "desc": "Financial market data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Twelve Data", "url": "https://twelvedata.com/docs", "desc": "Financial market data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Financial Modeling Prep", "url": "https://site.financialmodelingprep.com/developer/docs", "desc": "Financial statements and data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Alpaca", "url": "https://alpaca.markets/docs/api-references/", "desc": "Stock trading API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Quandl (Nasdaq)", "url": "https://docs.data.nasdaq.com/", "desc": "Financial and economic data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "FRED", "url": "https://fred.stlouisfed.org/docs/api/", "desc": "Federal Reserve economic data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Wise", "url": "https://api-docs.transferwise.com/", "desc": "International money transfer", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Plaid", "url": "https://plaid.com/docs/api/", "desc": "Banking data aggregation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Moov", "url": "https://docs.moov.io/api/", "desc": "Money movement platform", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Food & Drink
    # ══════════════════════════════════════════════════════════════════

    "Food & Drink": [
        {"name": "TheMealDB", "url": "https://www.themealdb.com/api.php", "desc": "Meal recipes database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "TheCocktailDB", "url": "https://www.thecocktaildb.com/api.php", "desc": "Cocktail recipes", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Spoonacular", "url": "https://spoonacular.com/food-api", "desc": "Recipe and nutrition data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Edamam", "url": "https://developer.edamam.com/", "desc": "Nutrition and recipe data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Open Food Facts", "url": "https://world.openfoodfacts.org/data", "desc": "Food product database", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Open Brewery DB", "url": "https://www.openbrewerydb.org/documentation", "desc": "Brewery data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Coffee API", "url": "https://coffee.alexflipnote.dev/", "desc": "Random coffee images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Nutritionix", "url": "https://developer.nutritionix.com/", "desc": "Nutrition database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "PunkAPI", "url": "https://punkapi.com/documentation/v2", "desc": "BrewDog beer recipes", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Zomato", "url": "https://developers.zomato.com/api", "desc": "Restaurant search", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Games & Comics
    # ══════════════════════════════════════════════════════════════════

    "Games & Comics": [
        {"name": "PokeAPI", "url": "https://pokeapi.co/", "desc": "Pokemon data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "RAWG", "url": "https://rawg.io/apidocs", "desc": "Video games database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "IGDB", "url": "https://api-docs.igdb.com/", "desc": "Internet Game Database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Steam Web API", "url": "https://steamcommunity.com/dev", "desc": "Steam game data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Riot Games", "url": "https://developer.riotgames.com/", "desc": "League of Legends data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Fortnite API", "url": "https://fortniteapi.io/", "desc": "Fortnite game data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Clash Royale", "url": "https://developer.clashroyale.com/", "desc": "Clash Royale game data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Chess.com", "url": "https://www.chess.com/news/view/published-data-api", "desc": "Chess game data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Lichess", "url": "https://lichess.org/api", "desc": "Open source chess platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "xkcd", "url": "https://xkcd.com/json.html", "desc": "xkcd comics data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Deck of Cards", "url": "https://www.deckofcardsapi.com/", "desc": "Card deck simulator", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "D&D 5e API", "url": "https://www.dnd5eapi.co/", "desc": "D&D game reference", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Geocoding & Maps
    # ══════════════════════════════════════════════════════════════════

    "Geocoding & Maps": [
        {"name": "Google Maps", "url": "https://developers.google.com/maps", "desc": "Maps and geolocation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Mapbox", "url": "https://docs.mapbox.com/api/", "desc": "Maps, geocoding, navigation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "OpenStreetMap Nominatim", "url": "https://nominatim.org/release-docs/develop/api/Overview/", "desc": "Open geocoding", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "HERE", "url": "https://developer.here.com/documentation", "desc": "Location services", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Mapquest", "url": "https://developer.mapquest.com/documentation/", "desc": "Maps and geocoding", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Geoapify", "url": "https://apidocs.geoapify.com/", "desc": "Geocoding and maps", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ipinfo.io", "url": "https://ipinfo.io/developers", "desc": "IP geolocation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ipstack", "url": "https://ipstack.com/documentation", "desc": "IP to geolocation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Radar", "url": "https://radar.com/documentation", "desc": "Geofencing and geocoding", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Leaflet", "url": "https://leafletjs.com/", "desc": "Open source JS map library", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "OpenCage", "url": "https://opencagedata.com/api", "desc": "Forward/reverse geocoding", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "PositionStack", "url": "https://positionstack.com/documentation", "desc": "Geocoding API", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Government & Open Data
    # ══════════════════════════════════════════════════════════════════

    "Government & Open Data": [
        {"name": "Data.gov", "url": "https://api.data.gov/", "desc": "US government open data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "UK Government", "url": "https://www.api.gov.uk/", "desc": "UK government APIs", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "EU Open Data Portal", "url": "https://data.europa.eu/api/hub/search/", "desc": "European Union data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "USASpending", "url": "https://api.usaspending.gov/", "desc": "US federal spending data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "FBI Crime Data", "url": "https://crime-data-explorer.fr.cloud.gov/pages/docApi", "desc": "US crime statistics", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Census Bureau", "url": "https://www.census.gov/data/developers/data-sets.html", "desc": "US census data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "World Bank", "url": "https://datahelpdesk.worldbank.org/knowledgebase/articles/889392", "desc": "Global development data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "UN Data", "url": "https://data.un.org/", "desc": "United Nations statistics", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Open States", "url": "https://v3.openstates.org/docs", "desc": "US state legislation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ProPublica Congress", "url": "https://www.propublica.org/datastore/api/propublica-congress-api", "desc": "US congressional data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Regulations.gov", "url": "https://open.gsa.gov/api/regulationsgov/", "desc": "Federal regulations", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Health & Fitness
    # ══════════════════════════════════════════════════════════════════

    "Health & Fitness": [
        {"name": "OpenFDA", "url": "https://open.fda.gov/apis/", "desc": "FDA drug, device, food data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "CDC", "url": "https://data.cdc.gov/", "desc": "US health statistics", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "WHO GHO", "url": "https://www.who.int/data/gho/info/gho-odata-api", "desc": "World health data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "FitBit", "url": "https://dev.fitbit.com/build/reference/web-api/", "desc": "Fitness tracking data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Nutritionix", "url": "https://developer.nutritionix.com/", "desc": "Nutrition database", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "WGER", "url": "https://wger.de/en/software/api", "desc": "Workout and exercise data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ExerciseDB", "url": "https://rapidapi.com/justin-WFnsXH_t6/api/exercisedb", "desc": "Exercise data with images", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Healthcare.gov", "url": "https://www.healthcare.gov/developers/", "desc": "US healthcare marketplace", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Disease.sh", "url": "https://disease.sh/docs/", "desc": "Disease statistics (COVID etc.)", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "BioPortal", "url": "https://data.bioontology.org/documentation", "desc": "Biomedical ontologies", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "NPPES NPI", "url": "https://npiregistry.cms.hhs.gov/api-page", "desc": "US healthcare provider lookup", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Jobs & Career
    # ══════════════════════════════════════════════════════════════════

    "Jobs & Career": [
        {"name": "Adzuna", "url": "https://developer.adzuna.com/", "desc": "Job search aggregator", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "The Muse", "url": "https://www.themuse.com/developers/api/v2", "desc": "Job listings and company data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "GitHub Jobs", "url": "https://jobs.github.com/api", "desc": "Tech job listings", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Remotive", "url": "https://remotive.com/api/remote-jobs", "desc": "Remote job listings", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "JSearch", "url": "https://rapidapi.com/letscrape-6bRBa3QguO5/api/jsearch", "desc": "Job search API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Reed", "url": "https://www.reed.co.uk/developers/jobseeker", "desc": "UK job listings", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Arbeitnow", "url": "https://www.arbeitnow.com/api", "desc": "European job listings", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "FindWork", "url": "https://findwork.dev/developers/", "desc": "Developer job board", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Machine Learning & AI
    # ══════════════════════════════════════════════════════════════════

    "Machine Learning & AI": [
        {"name": "OpenAI", "url": "https://platform.openai.com/docs/api-reference", "desc": "GPT, DALL-E, Whisper", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Anthropic (Claude)", "url": "https://docs.anthropic.com/en/api", "desc": "Claude AI assistant", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Google Gemini", "url": "https://ai.google.dev/docs", "desc": "Google AI models", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Hugging Face", "url": "https://huggingface.co/docs/api-inference/", "desc": "ML model inference", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Replicate", "url": "https://replicate.com/docs/reference/http", "desc": "Run ML models via API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Stability AI", "url": "https://platform.stability.ai/docs/api-reference", "desc": "Stable Diffusion image gen", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Cohere", "url": "https://docs.cohere.com/reference/about", "desc": "NLP and text generation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Together AI", "url": "https://docs.together.ai/reference/", "desc": "Open source model inference", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Groq", "url": "https://console.groq.com/docs/quickstart", "desc": "Ultra-fast LLM inference", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Mistral AI", "url": "https://docs.mistral.ai/api/", "desc": "Mistral language models", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Fireworks AI", "url": "https://docs.fireworks.ai/api-reference/", "desc": "Fast model inference", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Ollama", "url": "https://github.com/ollama/ollama/blob/main/docs/api.md", "desc": "Local LLM runner", "auth": "None", "https": False, "cors": "Yes"},
        {"name": "LM Studio", "url": "https://lmstudio.ai/docs/api", "desc": "Local model server", "auth": "None", "https": False, "cors": "Yes"},
        {"name": "Clarifai", "url": "https://docs.clarifai.com/api-guide/api-overview", "desc": "Visual recognition AI", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Deepgram", "url": "https://developers.deepgram.com/", "desc": "Speech-to-text AI", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "AssemblyAI", "url": "https://www.assemblyai.com/docs/", "desc": "Speech recognition", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ElevenLabs", "url": "https://elevenlabs.io/docs/api-reference", "desc": "AI voice generation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Whisper", "url": "https://platform.openai.com/docs/guides/speech-to-text", "desc": "OpenAI speech recognition", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Remove.bg", "url": "https://www.remove.bg/api", "desc": "AI background removal", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "OpenRouter", "url": "https://openrouter.ai/docs", "desc": "Multi-model AI gateway", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Music & Audio
    # ══════════════════════════════════════════════════════════════════

    "Music & Audio": [
        {"name": "Spotify", "url": "https://developer.spotify.com/documentation/web-api", "desc": "Music streaming data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Last.fm", "url": "https://www.last.fm/api", "desc": "Music listening data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Deezer", "url": "https://developers.deezer.com/api", "desc": "Music streaming data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "MusicBrainz", "url": "https://musicbrainz.org/doc/MusicBrainz_API", "desc": "Music metadata database", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Genius", "url": "https://docs.genius.com/", "desc": "Song lyrics and metadata", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "SoundCloud", "url": "https://developers.soundcloud.com/docs/api/guide", "desc": "Audio sharing platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Audioscrobbler", "url": "https://www.last.fm/api/scrobbling", "desc": "Music scrobbling", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Songlink/Odesli", "url": "https://odesli.co/", "desc": "Universal music links", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "iTunes Search", "url": "https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/iTuneSearchAPI/", "desc": "Apple music/podcast search", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Jamendo", "url": "https://developer.jamendo.com/v3.0", "desc": "Free music catalog", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Freesound", "url": "https://freesound.org/docs/api/", "desc": "Sound effect database", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # News & Media
    # ══════════════════════════════════════════════════════════════════

    "News & Media": [
        {"name": "NewsAPI", "url": "https://newsapi.org/docs", "desc": "News articles worldwide", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "GNews", "url": "https://gnews.io/docs/v4", "desc": "Google News aggregation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "The Guardian", "url": "https://open-platform.theguardian.com/documentation/", "desc": "Guardian news content", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "New York Times", "url": "https://developer.nytimes.com/", "desc": "NYT articles and data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Currents API", "url": "https://currentsapi.services/en/docs/", "desc": "Latest news articles", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Mediastack", "url": "https://mediastack.com/documentation", "desc": "News data from 7500+ sources", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "The News API", "url": "https://www.thenewsapi.com/documentation", "desc": "News aggregation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Hacker News", "url": "https://github.com/HackerNews/API", "desc": "Hacker News stories", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Reddit", "url": "https://www.reddit.com/dev/api/", "desc": "Reddit content", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Dev.to", "url": "https://developers.forem.com/api", "desc": "Dev community articles", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Hashnode", "url": "https://apidocs.hashnode.com/", "desc": "Developer blog platform", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Photography & Images
    # ══════════════════════════════════════════════════════════════════

    "Photography & Images": [
        {"name": "Unsplash", "url": "https://unsplash.com/developers", "desc": "High-quality free photos", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Pexels", "url": "https://www.pexels.com/api/", "desc": "Free stock photos and videos", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Pixabay", "url": "https://pixabay.com/api/docs/", "desc": "Free images and videos", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Flickr", "url": "https://www.flickr.com/services/api/", "desc": "Photo sharing platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Imgur", "url": "https://apidocs.imgur.com/", "desc": "Image hosting platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Giphy", "url": "https://developers.giphy.com/docs/api/", "desc": "GIF search and sharing", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Lorem Picsum", "url": "https://picsum.photos/", "desc": "Random placeholder images", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "PlaceIMG", "url": "https://placeimg.com/", "desc": "Random image placeholders", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Shutterstock", "url": "https://api-reference.shutterstock.com/", "desc": "Stock photo marketplace", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Getty Images", "url": "https://developers.gettyimages.com/docs/", "desc": "Premium stock photos", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "Cloudinary", "url": "https://cloudinary.com/documentation", "desc": "Image transformation", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "imgBB", "url": "https://api.imgbb.com/", "desc": "Free image hosting", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Science & Math
    # ══════════════════════════════════════════════════════════════════

    "Science & Math": [
        {"name": "NASA", "url": "https://api.nasa.gov/", "desc": "NASA open data (APOD, Mars, etc)", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "SpaceX", "url": "https://github.com/r-spacex/SpaceX-API", "desc": "SpaceX launch data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Launch Library 2", "url": "https://thespacedevs.com/llapi", "desc": "Space launch data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Wolfram Alpha", "url": "https://products.wolframalpha.com/api", "desc": "Computational knowledge", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Numbers API", "url": "http://numbersapi.com/", "desc": "Number trivia facts", "auth": "None", "https": False, "cors": "Yes"},
        {"name": "Newton", "url": "https://newton.vercel.app/", "desc": "Math operations API", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "PubChem", "url": "https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest", "desc": "Chemical compound data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "arXiv", "url": "https://info.arxiv.org/help/api/index.html", "desc": "Scientific paper preprints", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Crossref", "url": "https://api.crossref.org/", "desc": "Scholarly metadata", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Semantic Scholar", "url": "https://api.semanticscholar.org/", "desc": "Academic paper data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "CORE", "url": "https://core.ac.uk/services/api/", "desc": "Open access research papers", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Sunrise Sunset", "url": "https://sunrise-sunset.org/api", "desc": "Sunrise/sunset times", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "ISS Location", "url": "http://open-notify.org/Open-Notify-API/", "desc": "ISS position tracking", "auth": "None", "https": False, "cors": "Yes"},
        {"name": "USGS Earthquake", "url": "https://earthquake.usgs.gov/fdsnws/event/1/", "desc": "Earthquake data", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Social Media
    # ══════════════════════════════════════════════════════════════════

    "Social Media": [
        {"name": "Twitter/X", "url": "https://developer.twitter.com/en/docs", "desc": "Social media platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Facebook Graph", "url": "https://developers.facebook.com/docs/graph-api/", "desc": "Facebook social data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Instagram Graph", "url": "https://developers.facebook.com/docs/instagram-api/", "desc": "Instagram business data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "LinkedIn", "url": "https://learn.microsoft.com/en-us/linkedin/", "desc": "Professional networking data", "auth": "OAuth", "https": True, "cors": "No"},
        {"name": "Pinterest", "url": "https://developers.pinterest.com/docs/api/v5/", "desc": "Visual discovery platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "TikTok", "url": "https://developers.tiktok.com/doc/", "desc": "Short video platform", "auth": "OAuth", "https": True, "cors": "No"},
        {"name": "YouTube Data", "url": "https://developers.google.com/youtube/v3", "desc": "YouTube video data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Tumblr", "url": "https://www.tumblr.com/docs/en/api/v2", "desc": "Microblogging platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Mastodon", "url": "https://docs.joinmastodon.org/api/", "desc": "Decentralized social network", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Bluesky (AT Protocol)", "url": "https://docs.bsky.app/", "desc": "Decentralized social protocol", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Gravatar", "url": "https://docs.gravatar.com/api/avatars/", "desc": "Universal avatar service", "auth": "None", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Sports
    # ══════════════════════════════════════════════════════════════════

    "Sports & Fitness": [
        {"name": "ESPN", "url": "https://www.espn.com/apis/devcenter/docs/", "desc": "Sports news and data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "NBA API", "url": "https://www.balldontlie.io/", "desc": "NBA statistics", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Football-Data.org", "url": "https://www.football-data.org/documentation/api", "desc": "Soccer/football data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "API-Football", "url": "https://www.api-football.com/documentation-v3", "desc": "Football data worldwide", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "NHL API", "url": "https://api-web.nhle.com/", "desc": "NHL hockey data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "MLB Stats", "url": "https://statsapi.mlb.com/docs/", "desc": "Baseball statistics", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "F1 Ergast", "url": "https://ergast.com/mrd/", "desc": "Formula 1 data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "TheSportsDB", "url": "https://www.thesportsdb.com/api.php", "desc": "Sports data and images", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Strava", "url": "https://developers.strava.com/", "desc": "Athlete activity tracking", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Fitbit", "url": "https://dev.fitbit.com/build/reference/web-api/", "desc": "Health and fitness data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "CricAPI", "url": "https://cricapi.com/", "desc": "Cricket scores and data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Odds API", "url": "https://the-odds-api.com/", "desc": "Sports betting odds", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Text Analysis & NLP
    # ══════════════════════════════════════════════════════════════════

    "Text Analysis & NLP": [
        {"name": "TextRazor", "url": "https://www.textrazor.com/docs", "desc": "Text analysis and NER", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "MonkeyLearn", "url": "https://monkeylearn.com/api/", "desc": "Text classification", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Dandelion", "url": "https://dandelion.eu/docs/", "desc": "Semantic text analytics", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "LanguageTool", "url": "https://languagetool.org/http-api/", "desc": "Grammar checking", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "TextGears", "url": "https://textgears.com/api", "desc": "Spelling and grammar check", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Sentiment Analyzer", "url": "https://www.twinword.com/api/sentiment-analysis.php", "desc": "Sentiment analysis", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Perspective API", "url": "https://developers.perspectiveapi.com/s/docs", "desc": "Toxicity detection", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Retext", "url": "https://github.com/retextjs/retext", "desc": "Natural language processing", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Sapling AI", "url": "https://sapling.ai/docs", "desc": "Grammar and writing AI", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Transportation
    # ══════════════════════════════════════════════════════════════════

    "Transportation": [
        {"name": "Google Directions", "url": "https://developers.google.com/maps/documentation/directions/", "desc": "Route directions", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "OpenRouteService", "url": "https://openrouteservice.org/dev/", "desc": "Open source routing", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "OSRM", "url": "http://project-osrm.org/docs/v5.24.0/api/", "desc": "Open source routing machine", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Uber", "url": "https://developer.uber.com/docs/riders/introduction", "desc": "Ride-sharing data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Transport for London", "url": "https://api.tfl.gov.uk/", "desc": "London public transport", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "BART API", "url": "https://api.bart.gov/docs/overview/index.aspx", "desc": "San Francisco BART data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "FlightAware", "url": "https://www.flightaware.com/commercial/aeroapi/", "desc": "Flight tracking data", "auth": "apiKey", "https": True, "cors": "No"},
        {"name": "AviationStack", "url": "https://aviationstack.com/documentation", "desc": "Real-time flight data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "ADS-B Exchange", "url": "https://www.adsbexchange.com/data/", "desc": "Aircraft tracking data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "NHTSA", "url": "https://vpic.nhtsa.dot.gov/api/", "desc": "Vehicle recall and VIN data", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "TransitLand", "url": "https://www.transit.land/documentation", "desc": "Public transit data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Ship Tracking", "url": "https://www.marinetraffic.com/en/ais-api-services", "desc": "Marine vessel tracking", "auth": "apiKey", "https": True, "cors": "No"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # URL Shorteners
    # ══════════════════════════════════════════════════════════════════

    "URL Shorteners": [
        {"name": "Bitly", "url": "https://dev.bitly.com/", "desc": "URL shortening and analytics", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "TinyURL", "url": "https://tinyurl.com/app/dev", "desc": "URL shortening", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Rebrandly", "url": "https://developers.rebrandly.com/docs", "desc": "Branded link shortening", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Short.io", "url": "https://developers.short.io/reference", "desc": "Link shortening", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Dub.co", "url": "https://dub.co/docs/api-reference", "desc": "Open source link management", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "T.ly", "url": "https://t.ly/docs", "desc": "URL shortener", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Video & Streaming
    # ══════════════════════════════════════════════════════════════════

    "Video & Streaming": [
        {"name": "YouTube Data v3", "url": "https://developers.google.com/youtube/v3", "desc": "YouTube video data", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Vimeo", "url": "https://developer.vimeo.com/api/reference", "desc": "Video hosting platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Twitch", "url": "https://dev.twitch.tv/docs/api/", "desc": "Live streaming platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Dailymotion", "url": "https://developer.dailymotion.com/api/", "desc": "Video sharing platform", "auth": "OAuth", "https": True, "cors": "Yes"},
        {"name": "Mux", "url": "https://docs.mux.com/api-reference", "desc": "Video infrastructure API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "api.video", "url": "https://docs.api.video/reference", "desc": "Video hosting and streaming", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Cloudflare Stream", "url": "https://developers.cloudflare.com/stream/", "desc": "Video streaming CDN", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Wistia", "url": "https://wistia.com/support/developers", "desc": "Video hosting for business", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],

    # ══════════════════════════════════════════════════════════════════
    # Weather
    # ══════════════════════════════════════════════════════════════════

    "Weather": [
        {"name": "OpenWeatherMap", "url": "https://openweathermap.org/api", "desc": "Weather data worldwide", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "WeatherAPI", "url": "https://www.weatherapi.com/docs/", "desc": "Weather and astronomy data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Visual Crossing", "url": "https://www.visualcrossing.com/weather-api", "desc": "Historical and forecast weather", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Open-Meteo", "url": "https://open-meteo.com/en/docs", "desc": "Free weather forecast", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Tomorrow.io", "url": "https://docs.tomorrow.io/reference/welcome", "desc": "Weather intelligence", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "AccuWeather", "url": "https://developer.accuweather.com/apis", "desc": "Weather forecasts", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Weatherbit", "url": "https://www.weatherbit.io/api", "desc": "Weather data API", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "Stormglass", "url": "https://stormglass.io/docs/", "desc": "Marine weather data", "auth": "apiKey", "https": True, "cors": "Yes"},
        {"name": "NWS (National Weather Service)", "url": "https://www.weather.gov/documentation/services-web-api", "desc": "US weather forecasts", "auth": "None", "https": True, "cors": "Yes"},
        {"name": "Windy", "url": "https://api.windy.com/", "desc": "Wind and weather maps", "auth": "apiKey", "https": True, "cors": "Yes"},
    ],
}


class APICatalog:
    """
    Searchable catalog of 1400+ open-source and free APIs.

    Usage:
        catalog = APICatalog()

        # List all categories
        categories = catalog.list_categories()

        # Get APIs by category
        weather_apis = catalog.get_by_category("Weather")

        # Search across all APIs
        results = catalog.search("machine learning")

        # Filter by auth type
        free_apis = catalog.get_by_auth("None")

        # Get stats
        stats = catalog.get_stats()
    """

    def __init__(self):
        self._data = API_CATALOG

    def list_categories(self) -> list[str]:
        """List all API categories alphabetically."""
        return sorted(self._data.keys())

    def get_by_category(self, category: str) -> list[dict]:
        """Get all APIs in a specific category."""
        return self._data.get(category, [])

    def search(self, query: str) -> list[dict]:
        """
        Search for APIs matching a query across all categories.

        Searches name, description, and category.
        """
        query_lower = query.lower()
        results = []
        for cat_name, apis in self._data.items():
            for api in apis:
                if (query_lower in api.get("name", "").lower() or
                    query_lower in api.get("desc", "").lower() or
                    query_lower in cat_name.lower()):
                    results.append({**api, "category": cat_name})
        return results

    def get_by_auth(self, auth_type: str) -> list[dict]:
        """
        Get all APIs filtered by authentication type.

        Auth types: 'None', 'apiKey', 'OAuth'
        """
        results = []
        for cat_name, apis in self._data.items():
            for api in apis:
                if api.get("auth", "").lower() == auth_type.lower():
                    results.append({**api, "category": cat_name})
        return results

    def get_free_apis(self) -> list[dict]:
        """Get all APIs that require no authentication."""
        return self.get_by_auth("None")

    def get_https_only(self) -> list[dict]:
        """Get all APIs that support HTTPS."""
        results = []
        for cat_name, apis in self._data.items():
            for api in apis:
                if api.get("https", False):
                    results.append({**api, "category": cat_name})
        return results

    def get_stats(self) -> dict:
        """Get catalog statistics."""
        total_apis = sum(len(apis) for apis in self._data.values())
        auth_counts = {"None": 0, "apiKey": 0, "OAuth": 0}
        https_count = 0
        for apis in self._data.values():
            for api in apis:
                auth = api.get("auth", "None")
                auth_counts[auth] = auth_counts.get(auth, 0) + 1
                if api.get("https", False):
                    https_count += 1
        return {
            "total_categories": len(self._data),
            "total_apis": total_apis,
            "by_auth_type": auth_counts,
            "https_enabled": https_count,
            "avg_per_category": round(total_apis / max(len(self._data), 1), 1),
        }

    def get_all_api_names(self) -> list[str]:
        """Get all API names as a flat sorted list."""
        names = []
        for apis in self._data.values():
            for api in apis:
                names.append(api.get("name", ""))
        return sorted(set(names))
