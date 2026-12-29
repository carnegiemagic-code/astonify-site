#!/usr/bin/env python3
"""Builds astonify.com. Edit the text below, run `python3 build.py`, then push.

Rebuilt Oct 2026 from the last good copy of the old WordPress site (Internet Archive, Sept 2022),
updated to how the show is sold now: venues and private hosts hire it, in person (no more Zoom).
Rules for copy here: no em dashes, no prices, never describe how a routine works.
"""
import datetime
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PHONE = "615-549-5103"
PHONE_LINK = "tel:+16155495103"
EMAIL = "info@carnegiemagic.com"
SITE = "https://astonify.com/"
INDEXNOW_KEY = "0bfb664d1b504f5d803e57070e23e5fc"  # lets us tell Bing/IndexNow about new pages; the key file is published at the site root
MAGO_FORM_ID = "e53a8875-e511-11ee-87d5-1a8035880eaa"  # same form as carnegiemagic.com/contact/

NAV = [("", "Home"), ("the-show/", "The Show"), 
       ("about/", "About Carnegie"), ("book/", "Book the Show")]

SCHEMA = """<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@graph": [
  {"@type": "WebSite", "@id": "https://astonify.com/#site", "url": "https://astonify.com/", "name": "The Astonify Show",
   "publisher": {"@id": "https://carnegiemagic.com/#dean"}},
  {"@type": "Person", "@id": "https://carnegiemagic.com/#dean", "name": "Dean Carnegie",
   "alternateName": "Carnegie, The Artist of Mystery", "jobTitle": "Illusionist and magic historian",
   "url": "https://carnegiemagic.com/", "image": "https://astonify.com/img/tedx.jpg",
   "homeLocation": {"@type": "City", "name": "Nashville, Tennessee"},
   "sameAs": ["https://carnegiemagic.com/", "https://themagicdetective.com/", "https://magicdetectivepodcast.com/",
              "https://art.carnegiemagic.com/", "https://www.youtube.com/@ArtistofMystery"]},
  {"@type": "Service", "@id": "https://astonify.com/#show", "name": "The Astonify Show",
   "alternateName": "Astonify", "serviceType": "Interactive magic and mind reading show",
   "description": "An interactive theater experience of magic, sleight of hand and mind reading, created and performed by Nashville illusionist Dean Carnegie for an intimate room of adults (ages 16 and up). Available all year for hotels, venues, clubs and private events.",
   "url": "https://astonify.com/", "image": "https://astonify.com/img/og2026.jpg",
   "provider": {"@id": "https://carnegiemagic.com/#dean"},
   "areaServed": [{"@type": "City", "name": "Nashville, Tennessee"}, {"@type": "State", "name": "Tennessee"}, {"@type": "Country", "name": "United States"}],
   "audience": {"@type": "PeopleAudience", "suggestedMinAge": 16},
   "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Astonify shows", "itemListElement": [
     {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "The Astonify Show", "url": "https://astonify.com/the-show/"}}]},
   "review": [
     {"@type": "Review", "reviewBody": "Fun, Mystifying, Attention Grabbing! Our group thoroughly enjoyed seeing Dean Carnegie's Astonify Show.",
      "author": {"@type": "Person", "name": "Erin Clark", "jobTitle": "Executive Director, Fauquier History Museum at the Old Jail"}},
     {"@type": "Review", "reviewBody": "You gave a terrific performance, witty, colorful and fun as well as magical and confounding.",
      "author": {"@type": "Person", "name": "Dr. Donn B. Murphy", "jobTitle": "President, The National Theatre, Washington D.C."}}]}
 ]
}
</script>"""

# old WordPress addresses -> closest new page, so old links and Google listings still land somewhere useful
OLD_PAGES = {"christmas/": "the-show/", "home/": "", "synopsis/": "the-show/", "tour/": "the-show/", "bio/": "about/",
             "contact/": "book/", "holiday/": "the-show/", "privacy-policy/": "privacy/"}

REVIEWS = [
    ("Fun, Mystifying, Attention Grabbing!",
     "Our group thoroughly enjoyed seeing Dean Carnegie's Astonify Show, and could not stop talking about the various "
     "tricks he did. Dean was a pleasure to work with and easy to coordinate with. We look forward to seeing the show again!",
     "Erin Clark, Executive Director", "Fauquier History Museum at the Old Jail, Warrenton, Virginia"),
    ("Terrific Performance",
     "You gave a terrific performance, witty, colorful and fun as well as magical and confounding. How DID you do that?! "
     "In addition, you were not just easy to deal with offstage, but relaxed, genial and pleasant.",
     "Dr. Donn B. Murphy, President", "The National Theatre, Washington D.C."),
]

VIDEO_ID = "URUODQ2wFEM"  # The Astonify Show by Dean Carnegie (Dean chose this one, Oct 10 2026)

FAQ_SCHEMA = """<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "FAQPage",
 "mainEntity": [
  {
   "@type": "Question",
   "name": "What is The Astonify Show?",
   "acceptedAnswer": {
    "@type": "Answer",
    "text": "An interactive theater experience: an evening of magic, sleight of hand and mind reading for adults, with surreal stories from the history of conjuring. It is created and performed by Nashville illusionist and magic historian Dean Carnegie."
   }
  },
  {
   "@type": "Question",
   "name": "Who is it for?",
   "acceptedAnswer": {
    "@type": "Answer",
    "text": "Adults. Astonify is designed for ages sixteen and up."
   }
  },
  {
   "@type": "Question",
   "name": "How long is the show?",
   "acceptedAnswer": {
    "@type": "Answer",
    "text": "75 minutes, so there is time for dinner before or drinks after."
   }
  },
  {
   "@type": "Question",
   "name": "Will I have to go on stage?",
   "acceptedAnswer": {
    "@type": "Answer",
    "text": "Only if you want to. Some mysteries involve the whole room at once, and others need a guest or two to step forward. Nobody is pushed into anything."
   }
  },
  {
   "@type": "Question",
   "name": "Where is it performed?",
   "acceptedAnswer": {
    "@type": "Answer",
    "text": "Astonify is based in Nashville, Tennessee, and is available to travel. Hotels, venues, clubs and private hosts can bring the show to their own room."
   }
  },
  {
   "@type": "Question",
   "name": "How do I book it?",
   "acceptedAnswer": {
    "@type": "Answer",
    "text": "Use the form on the Book the Show page, or call 615-549-5103. Tell us the date, the room and roughly how many guests."
   }
  }
 ]
}
</script>"""

SHOW_VIDEO_ID = "KJwryN8Tdjo"  # The Astonify Show Interview, on The Show page (Dean chose this one, Oct 10 2026)


def page(slug, title, description, body, extra_head="", body_end=""):
    root = "../" if slug else ""
    current = ' aria-current="page"'
    nav = "".join(
        f'<a href="{root}{s or "./"}"{current if s == slug else ""}>{label}</a>'
        for s, label in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{SITE}{slug}">
<link rel="icon" href="{root}img/icon.jpg">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:image" content="{SITE}img/og2026.jpg">
<meta property="og:url" content="{SITE}{slug}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
{extra_head}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Lora:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css?v=1228c">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="{root or './'}"><img src="{root}img/logo.png" alt="Astonify" width="180" height="55"></a>
    <nav aria-label="Main">{nav}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <img src="{root}img/logo.png" alt="" width="200" height="61" class="foot-logo">
    <p class="foot-tag">Where Mysteries Abound</p>
    <p><a href="{PHONE_LINK}">{PHONE}</a> &middot; <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p>The Astonify Show is produced by DAC Productions and Carnegie Magic, Nashville, Tennessee.<br>
    More about Dean Carnegie at <a href="https://carnegiemagic.com/">CarnegieMagic.com</a>.</p>
    <p class="small"><a href="{root}privacy/">Privacy</a> &middot; &copy; 2026 Carnegie Magic</p>
  </div>
</footer>
{body_end}
</body>
</html>
"""


def reviews_block():
    cards = "".join(f"""
    <figure class="review">
      <h3>{html.escape(h)}</h3>
      <blockquote>&ldquo;{html.escape(q)}&rdquo;</blockquote>
      <figcaption><strong>{html.escape(who)}</strong><br>{html.escape(where)}</figcaption>
    </figure>""" for h, q, who, where in REVIEWS)
    return f'<section class="band"><div class="wrap"><h2 class="center">What people say</h2><div class="reviews">{cards}</div></div></section>'


def video_block(root, vid=VIDEO_ID, caption="The Astonify Show by Dean Carnegie"):
    return f"""<div class="video">
      <div class="video-frame"><iframe src="https://www.youtube.com/embed/{vid}" title="{caption}" loading="lazy"
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
        referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
      <span class="video-cap">{caption}</span>
    </div>"""


def cta(root, text="Bring Astonify to your hotel, venue or private event."):
    return f"""<section class="cta"><div class="wrap center">
  <p class="cta-line">{text}</p>
  <a class="btn" href="{root}book/">Ask about a date</a>
  <p class="small">Or call <a href="{PHONE_LINK}">{PHONE}</a></p>
</div></section>"""


# ---------------------------------------------------------------- pages

HOME = f"""
<div class="banner"><img src="img/astonify2026.jpg" alt="Carnegie the Illusionist. Astonify: Where Mysteries Abound" width="2000" height="1314"></div>
<section class="hero"><div class="wrap hero-in">
  <div class="hero-text">
    <h1>An evening of magic, mystery, and the miraculous!</h1>
    <p class="lead">Prepare for a night of mystifying illusions and wild feats of thought reading. ASTONIFY is an interactive theater experience that brings the impossible within a few feet of your chair, and you might even become part of the show.</p>
    <p>Created and performed by Nashville illusionist Dean Carnegie, it is a sophisticated night out, just for adults. An evening where mysteries abound, confound, and astound!</p>
    <div class="btns"><a class="btn" href="book/">Bring the show to your venue</a>
    <a class="btn ghost" href="the-show/">About the show</a></div>
  </div>
</div></section>
<section class="facts"><div class="wrap facts-in"><div><strong>65 seats</strong><span>Every guest is close to the magic</span></div><div><strong>75 minutes</strong></div><div><strong>Made for adults</strong><span>A date night or a night out with friends</span></div></div></section>
<section class="band"><div class="wrap split"><div><h2>Experience the Magic, Don&rsquo;t Just Watch!</h2>
<p>Stage magic, sleight of hand and mental mysteries, all in one evening and all in one intimate room. There are no bad seats and no giant screens. There is only you, the magician, and something that cannot be happening.</p>
<p>Some mysteries take hold of the whole room at once. Others need a guest or two to step forward. Either way, you will be closer to the magic than you have ever been.</p>
<p>Between the mysteries are surreal stories from the history of conjuring, told by a master historian of magic.</p>
<p>You will laugh, you will wonder, and you will still be asking &ldquo;How did he do that?&rdquo; on the way home.</p><p><a href="the-show/">Read more about the show &rarr;</a></p></div>
  <div><img class="photo" src="img/tedx.jpg" alt="Dean Carnegie on the TEDx stage" loading="lazy"></div></div></section>
{reviews_block()}
<section class="band"><div class="wrap narrow">
  <h2 class="center">About Dean Carnegie</h2>
  <p>Dean Carnegie was eight years old when he saw the 1953 movie <em>Houdini</em>, and he has been chasing the impossible ever since. The Nashville illusionist and escape artist has spent 30 years on stage and given more than 8,000 shows.</p>
  <p>He has performed for three U.S. Presidents, given a TEDx talk, been the only on-screen expert in a French television documentary on Houdini, and escaped from a steel straitjacket at The National Theatre in Washington, D.C. For five years he performed in and co-ran the Underground Magic Theater, a 50-seat venue where the audience sat just a few feet from the magic.</p>
  <p>In October 2026 The Tennessean put his story on its front page, and he was a guest on NewsChannel 5's Talk of the Town. He also hosts The Magic Detective Podcast and The Houdini Podcast.</p>
  <p class="center"><a href="about/">More about Dean Carnegie &rarr;</a></p>
</div></section>
{cta("")}
"""

HOME_REDIRECT = """<script>
// old WordPress links like astonify.com/?page_id=496 land here; send them to the matching new page
(function(){var p=new URLSearchParams(location.search).get('page_id');
var m={'496':'the-show/','571':'privacy/'};if(p&&m[p])location.replace(m[p]);})();
</script>"""

SHOW = f"""
<section class="pagehead"><div class="wrap narrow center">
  <p class="kicker">The Show</p>
  <h1>An interactive theater experience</h1>
</div></section>
<section class="band"><div class="wrap split"><div>
    <p class="lead">The Astonify Show is a theatrical magic show designed for a small, intimate audience.</p>
    <p>Expect mystifying illusions, sleight of hand and wild feats of mind reading, all performed close up, with the audience as part of the evening.</p>
    <p>Some routines the whole room does together. Others need a guest or two to step forward. Nobody is pushed into anything, and everybody ends up closer to the magic than they expected.</p>
    <h2>Surreal stories</h2>
    <p>Between the mysteries are surreal stories from the history of conjuring, told by a master historian of magic. Meet outrageous showmen, bitter rivals and daredevils who risked everything for applause. Expect big laughs, a few gasps, and surprises you will never see coming.</p>
    <h2>Not a show for children</h2>
    <p>Astonify is designed for ages sixteen and up. It is a sophisticated 75 minutes of marvels and mysteries for adult minded people.</p>
  </div><div><img class="photo" src="../img/escape.jpg" alt="Dean Carnegie, hands raised, locked in handcuffs and chains in front of a red stage curtain" width="831" height="1248"></div></div></section>
<section class="band dark"><div class="wrap narrow">
  <h2 class="center">Where it works best</h2>
  <p>Astonify is built for a room rather than a large theater. A hotel banquet room, a private club or an intimate performance space all suit it. Every guest should be close enough to see everything.</p>
  <p>Tell us the date, the room and roughly how many guests, and we will take it from there.</p>
</div></section>
<section class="band"><div class="wrap narrow">
  <h2 class="center">Questions people ask</h2>
    <details class="faq"><summary>What is The Astonify Show?</summary><p>An interactive theater experience: an evening of magic, sleight of hand and mind reading for adults, with surreal stories from the history of conjuring. It is created and performed by Nashville illusionist and magic historian Dean Carnegie.</p></details>
    <details class="faq"><summary>Who is it for?</summary><p>Adults. Astonify is designed for ages sixteen and up.</p></details>
    <details class="faq"><summary>How long is the show?</summary><p>75 minutes, so there is time for dinner before or drinks after.</p></details>
    <details class="faq"><summary>Will I have to go on stage?</summary><p>Only if you want to. Some mysteries involve the whole room at once, and others need a guest or two to step forward. Nobody is pushed into anything.</p></details>
    <details class="faq"><summary>Where is it performed?</summary><p>Astonify is based in Nashville, Tennessee, and is available to travel. Hotels, venues, clubs and private hosts can bring the show to their own room.</p></details>
    <details class="faq"><summary>How do I book it?</summary><p>Use the form on the Book the Show page, or call 615-549-5103. Tell us the date, the room and roughly how many guests.</p></details>
</div></section>
{cta("../")}
"""


ABOUT = f"""
<section class="pagehead"><div class="wrap narrow center">
  <p class="kicker">About Carnegie</p>
  <h1>Dean Carnegie, The Artist of Mystery</h1>
</div></section>
<section class="band"><div class="wrap split">
  <div><p class="lead">Dean Carnegie was eight years old when he saw the 1953 movie <em>Houdini</em>. He has been chasing the impossible ever since.</p>
  <p>He was coached in the art of escape by Steve &ldquo;Mr. Escape&rdquo; Baker, and is one of only two performers authorized to perform Baker's Tug of War Rope Escape. He also considers Denny Haney of the Denny &amp; Lee Magic Studio and Cesareo Pelaez of the Le Grand David Spectacular Magic Company as his illusion mentors.</p>
  <p>In thirty years on stage he has given more than eight thousand shows. He has performed for three U.S. Presidents, stood on the TEDx stage, been the only on-screen expert in a French television documentary on Houdini, and escaped from a steel straitjacket at The National Theatre in Washington, D.C.</p>
  <p>For five years he performed in and co-ran The Underground Magic Theater, a fifty seat venue where the audience sat just a few feet from the magic. That is still where he loves to work: close enough for you to see everything, and still not believe it.</p>
  <p>Now based in Nashville, he made the front page of The Tennessean in October 2026 and was a guest on NewsChannel 5's Talk of the Town. ASTONIFY is his newest evening of mysteries, surreal stories and surprises.</p></div>
  <div><img class="photo" src="../img/tedx.jpg" alt="Dean Carnegie on the TEDx stage"></div>
</div></section>
<section class="band dark"><div class="wrap narrow">
  <h2>A few of the rooms he has played</h2>
  <ul class="creds">
    <li>Performed for three U.S. Presidents.</li>
    <li>Appeared at The National Theatre in Washington, D.C., in its Helen Hayes Gallery.</li>
    <li>Spoke on the TEDx stage: <em>A Magician's Best Trick: Reality</em>.</li>
    <li>The only on-screen expert in Arte&rsquo;s French television documentary on Houdini.</li>
    <li>Performed in and co-ran a fifty seat venue, The Underground Magic Theater, for five years.</li>
  </ul>
</div></section>
<section class="band"><div class="wrap narrow">
  <h2>The Magic Detective</h2>
  <p>Carnegie is also a historian of magic. He writes <a href="https://themagicdetective.com/">The Magic Detective</a>, with more than seven hundred articles on magic history since 2011, and hosts <a href="https://magicdetectivepodcast.com/">The Magic Detective Podcast</a> and The Houdini Podcast.</p>
  <p>For everything else, including his larger stage shows, visit <a href="https://carnegiemagic.com/">CarnegieMagic.com</a>.</p>
</div></section>
{cta("../")}
"""

BOOK = f"""
<section class="pagehead"><div class="wrap narrow center">
  <p class="kicker">Book the Show</p>
  <h1>Bring Astonify to your room</h1>
  <p class="lead">Tell us the date you have in mind, where the show would be, and roughly how many guests.
  We will come back to you with availability and details.</p>
</div></section>
<section class="band"><div class="wrap narrow">
  <div class="contact-row">
    <div><strong>Call</strong><a href="{PHONE_LINK}">{PHONE}</a></div>
    <div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
  <p class="center">Press enquiries are welcome at the same address.</p>
  <div class="form-box">
    <script src="https://mago.co/Scripts/form.js"></script>
    <script>
      var magoForm = new MagoForm();
      magoForm.initialize({{'formId':'{MAGO_FORM_ID}','autoResize':true,'ssl':true}});
      magoForm.display();
    </script>
    <noscript><p>The booking form needs JavaScript. Please call or email instead.</p></noscript>
  </div>
</div></section>
"""

PRIVACY = f"""
<section class="pagehead"><div class="wrap narrow center"><h1>Privacy</h1></div></section>
<section class="band"><div class="wrap narrow">
  <p>This website is run by Carnegie Magic. It does not use advertising trackers and does not sell or share
  your information.</p>
  <p>If you send an enquiry through the booking form, the details you type in (such as your name, email address,
  phone number and event details) are delivered to us by our booking form provider so that we can reply to you.
  We use them only to answer your enquiry and arrange your event.</p>
  <p>Videos on this site are played by YouTube, which has its own privacy policy.</p>
  <p>To ask what we hold about you, or to have it deleted, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>
"""

NOT_FOUND = """
<section class="pagehead"><div class="wrap narrow center">
  <h1>This page has vanished</h1>
  <p class="lead">A fine trick, but not the one we intended.</p>
  <p><a class="btn" href="/">Back to the Astonify home page</a></p>
</div></section>
"""

PAGES = [
    ("", "The Astonify Show | Interactive Magic Show for Adults, Nashville | Dean Carnegie",
     "Astonify is an interactive theater experience of magic, mind reading and mystery for adults, by Nashville illusionist Dean Carnegie. Bring it to your hotel, venue or private event.",
     HOME, SCHEMA, HOME_REDIRECT),
    ("the-show/", "The Show: Interactive Magic and Mind Reading for Adults | Astonify, Nashville",
     "Stage magic, sleight of hand and mind reading, performed close up in an intimate room for guests aged 16 and up.",
     SHOW, FAQ_SCHEMA, ""),
    ("about/", "About Dean Carnegie, Nashville Illusionist | The Astonify Show",
     "Dean Carnegie, The Artist of Mystery: Nashville illusionist and magic historian. Thirty years, more than eight thousand shows.",
     ABOUT, "", ""),
    ("book/", "Book the Show | The Astonify Show, Nashville",
     "Bring The Astonify Show to your hotel, venue, club or private evening. Ask about availability.",
     BOOK, "", ""),
    ("privacy/", "Privacy | The Astonify Show", "Privacy information for astonify.com.", PRIVACY, "", ""),
]


# llms.txt: a plain summary for AI assistants (the emerging llmstxt.org convention)
LLMS = f"""# The Astonify Show

> An interactive theater experience of magic, sleight of hand and mind reading for adults, created and performed by
> Dean Carnegie, a Nashville, Tennessee illusionist and magic historian. Built for an intimate room, ages 16 and up.
> 75 minutes. Available all year to hotels, venues, clubs and private hosts.

- Performer: Dean Carnegie, "The Artist of Mystery". Thirty years as a full time performer, more than eight thousand
  shows, performed for three U.S. Presidents, a TEDx speaker, the only on-screen expert in Arte's French television documentary on
  Houdini. Writes The Magic Detective and hosts The Magic Detective Podcast and The Houdini Podcast.
- Booking: {SITE}book/ or {PHONE}, {EMAIL}

## Pages
- [Home]({SITE}): what the evening is and reviews
- [The Show]({SITE}the-show/): the show in detail, with common questions answered
- [About Dean Carnegie]({SITE}about/): the performer
- [Book the Show]({SITE}book/): enquiry form, phone and email
"""


def write(path, text):
    full = os.path.join(HERE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def redirect(target):
    url = SITE + target
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>
<link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0; url={url}"></head>
<body><p>This page has moved to <a href="{url}">{url}</a>.</p></body></html>
"""


def main():
    for slug, title, desc, body, head, end in PAGES:
        write(slug + "index.html", page(slug, title, desc, body, head, end))
    write("404.html", page("404/", "Page not found | The Astonify Show", "Page not found.", NOT_FOUND)
          .replace('href="../', 'href="/').replace('src="../', 'src="/'))
    for old, new in OLD_PAGES.items():
        write(old + "index.html", redirect(new))
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
            "PerplexityBot", "Google-Extended", "Applebot", "Applebot-Extended"]
    write("robots.txt", "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
          + f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    write("llms.txt", LLMS)
    write("googlec8bfc5404bcb4d2b.html", "google-site-verification: googlec8bfc5404bcb4d2b.html")  # Search Console
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    urls = "".join(f"<url><loc>{SITE}{s}</loc><lastmod>{datetime.date.today()}</lastmod></url>" for s, *_ in PAGES if s != "privacy/")
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("CNAME", "astonify.com\n")
    print("built", len(PAGES), "pages")


if __name__ == "__main__":
    main()
