"""Builds Elementor data for three new pages on abdelmonemhassan.com from the site's own widget styles."""
import json, secrets, sys

USED = set()


def rid():
    while True:
        i = secrets.token_hex(4)[:7]
        if i not in USED:
            USED.add(i)
            return i


GOLD = '#ffc576'
CARD = '#313552'
DARK2 = '#23263D'


def px(t, r, b, l):
    return {'unit': 'px', 'top': str(t), 'right': str(r), 'bottom': str(b), 'left': str(l), 'isLinked': False}


def section(cols, bg=None, pad=(90, 0, 90, 0), pad_m=(60, 15, 60, 15), anchor=None, structure=None):
    if bg:
        pad = (pad[0], 40, pad[2], 40)
        pad_m = (pad_m[0], 20, pad_m[2], 20)
    s = {'padding': px(*pad), 'padding_mobile': px(*pad_m)}
    if bg:
        s.update({'background_background': 'classic', 'background_color': bg})
    if anchor:
        s['_element_id'] = anchor
    if structure:
        s['structure'] = structure
    return {'id': rid(), 'elType': 'section', 'settings': s, 'elements': cols, 'isInner': False}


def col(size, widgets, mobile=None, pad=None):
    s = {'_column_size': size, '_inline_size': {33: 33.333, 25: 25, 50: 50, 60: 60, 40: 40, 100: None}.get(size, size)}
    if mobile:
        s['_inline_size_mobile'] = mobile
    if size < 100:
        s['_inline_size_tablet'] = mobile or 100
    if pad:
        s['padding'] = px(*pad)
    return {'id': rid(), 'elType': 'column', 'settings': s, 'elements': widgets, 'isInner': False}


def widget(kind, settings):
    return {'id': rid(), 'elType': 'widget', 'widgetType': kind, 'settings': settings, 'elements': []}


def textbox(top, title, desc='', center=False, size=40, mb=40):
    s = {
        'box_top_title_text': top,
        'box_title_text': '<p>' + title + '</p>',
        'box_description': ('<p>' + desc + '</p>') if desc else '',
        'top_title_typography_typography': 'custom', 'top_title_typography_font_family': 'HK Grotesk',
        'top_title_typography_font_size': {'unit': 'px', 'size': 14, 'sizes': []},
        'top_title_typography_text_transform': 'uppercase', 'top_title_typography_font_weight': '600',
        'top_title_color': GOLD, 'top_title_margin': px(0, 0, 5, 0),
        'main_title_typography_typography': 'custom', 'main_title_typography_font_family': 'Playfair Display',
        'main_title_typography_font_weight': '700',
        'main_title_typography_font_size': {'unit': 'px', 'size': size, 'sizes': []},
        'main_title_typography_font_size_mobile': {'unit': 'px', 'size': min(size, 30), 'sizes': []},
        'main_title_color': '#ffffff', 'main_title_margin': px(0, 0, 15, 0),
        'desc_color': '#ffffff', 'desc_typography_typography': 'custom',
        'desc_typography_font_size': {'unit': 'px', 'size': 17, 'sizes': []},
        '_margin': px(0, 0, mb, 0),
    }
    if center:
        s['box_text_align'] = 'center'
    return widget('growth-text-box', s)


def text(html, color='#FFFFFF', center=False, size=16):
    s = {'editor': html, 'text_color': color, 'typography_typography': 'custom',
         'typography_font_size': {'unit': 'px', 'size': size, 'sizes': []},
         'typography_line_height': {'unit': 'em', 'size': 1.7, 'sizes': []}, '_css_classes': 'monem-links'}
    if center:
        s['align'] = 'center'
    return widget('text-editor', s)


def feature(icon, title, content):
    return widget('feature-box', {
        'feature_icon_type': 'icon', 'feature_icon': icon, 'feature_title': title,
        'feature_content': '<p>' + content + '</p>',
        'feature_padding': px(0, 0, 0, 0), 'feature_text_align': 'left',
        'feature_box_transform': 'translateY(0)', 'feature_box_hover_transform': 'translateY(0)',
        'icon_size': {'unit': 'px', 'size': 36, 'sizes': []}, 'icon_color': GOLD, 'hover_icon_color': GOLD,
        'feature_title_typography_typography': 'custom',
        'feature_title_typography_font_size': {'unit': 'px', 'size': 20, 'sizes': []},
        'feature_title_typography_font_weight': '700',
        'feature_content_typography_typography': 'custom', 'feature_content_typography_font_family': 'HK Grotesk',
        'feature_content_typography_font_size': {'unit': 'px', 'size': 16, 'sizes': []},
        'feature_content_typography_font_weight': '300', '_margin': px(0, 0, 30, 0),
    })


def button(label, url, size=14, center=False, mt=10):
    s = {
        'text': label, 'button_text_color': GOLD, 'button_padding': px(12, 34, 12, 34),
        'button_border_border': 'solid',
        'button_border_width': {'unit': 'px', 'top': '1', 'right': '1', 'bottom': '1', 'left': '1', 'isLinked': True},
        'button_border_color': GOLD,
        'button_radius': {'unit': 'px', 'top': '3', 'right': '3', 'bottom': '3', 'left': '3', 'isLinked': True},
        'button_hover_color': '#1f2235', 'hover_background_background': 'classic', 'hover_background_color': GOLD,
        'button_text_typography_typography': 'custom', 'button_text_typography_font_family': 'HK Grotesk',
        'button_text_typography_font_size': {'unit': 'px', 'size': size, 'sizes': []},
        'button_text_typography_font_weight': '600', 'button_text_typography_text_transform': 'uppercase',
        'button_title_color': GOLD, 'button_hover_title_color': '#1f2235',
        'link': {'url': url, 'is_external': '', 'nofollow': '', 'custom_attributes': ''},
        '_margin': px(mt, 15, 0, 0), '_element_width': 'auto',
    }
    if center:
        s['_css_classes'] = 'monem-center'
        s.pop('_element_width')
    return widget('growth_button', s)


def price(title, desc_html, amount, period, btn, url, icon, ribbon=''):
    s = {'pricing_title': title, 'price_content_editor': desc_html, 'growth_currency_symbol': 'dollar',
         'growth_price': str(amount), 'growth_period': period, 'growth_button_text': btn,
         'pricing_button_background_background': 'classic', 'pricing_button_background_color': CARD,
         'pricing_button_hover_background_background': 'classic',
         '__globals__': {'pricing_button_background_color': '',
                         'pricing_button_hover_background_color': 'globals/colors?id=bb95f9f'},
         'growth_button_link': {'url': url, 'is_external': '', 'nofollow': '', 'custom_attributes': ''},
         'headericon': icon, '_css_classes': 'monem-price', '_margin': px(0, 0, 30, 0)}
    if ribbon:
        s['ribbon_text'] = ribbon
    return widget('growth-pricing-table-addons', s)


def faq(items):
    tabs = [{'_id': rid(), 'tab_title': q, 'tab_content': '<p>' + a + '</p>'} for q, a in items]
    return widget('accordion', {
        'tabs': tabs, 'title_html_tag': 'h3', 'icon_align': 'right',
        'selected_icon': {'value': 'fas fa-plus', 'library': 'fa-solid'},
        'selected_active_icon': {'value': 'fas fa-minus', 'library': 'fa-solid'},
        'border_width': {'unit': 'px', 'size': 1, 'sizes': []}, 'border_color': '#3B3F5C',
        'title_background': CARD, 'title_color': '#FFFFFF', 'tab_active_color': GOLD,
        'icon_color': GOLD, 'icon_active_color': GOLD,
        'title_typography_typography': 'custom', 'title_typography_font_family': 'HK Grotesk',
        'title_typography_font_size': {'unit': 'px', 'size': 18, 'sizes': []}, 'title_typography_font_weight': '600',
        'title_padding': px(20, 24, 20, 24), 'content_background_color': DARK2, 'content_color': '#D9DAE3',
        'content_typography_typography': 'custom', 'content_typography_font_family': 'HK Grotesk',
        'content_typography_font_size': {'unit': 'px', 'size': 16, 'sizes': []},
        'content_typography_line_height': {'unit': 'em', 'size': 1.7, 'sizes': []},
        'content_padding': px(20, 24, 20, 24), '_css_classes': 'monem-faq', 'faq_schema': '',
    })


def video(v, ratio, caption):
    return [widget('video', {
        'video_type': 'hosted', 'hosted_url': {'url': v['url'], 'id': v['id']},
        'show_image_overlay': 'yes', 'image_overlay': {'url': v['poster_url'], 'id': v['poster']},
        'lazy_load': 'yes', 'show_play_icon': 'yes', 'preload': 'none', 'controls': 'yes',
        'download_button': '', 'aspect_ratio': ratio, '_margin': px(0, 0, 8, 0),
        '_border_radius': {'unit': 'px', 'top': '6', 'right': '6', 'bottom': '6', 'left': '6', 'isLinked': True},
    }), text('<p><strong>' + caption[0] + '</strong><br>' + caption[1] + '</p>', '#D9DAE3', size=14)]


def cta(top, title, desc, label, url):
    return section([col(100, [textbox(top, title, desc, center=True, mb=10), button(label, url, center=True, mt=20)])],
                   bg=CARD)


def three_cards(top, title, desc, cards, bg=None, anchor=None):
    head = section([col(100, [textbox(top, title, desc, mb=0)])], pad=(90, 0, 30, 0), pad_m=(60, 15, 20, 15),
                   bg=bg, anchor=anchor)
    rows = []
    for i in range(0, len(cards), 3):
        chunk = cards[i:i + 3]
        rows.append(section([col(33, [feature(*c)], pad=(0, 25, 0, 0)) for c in chunk], bg=bg,
                            pad=(10, 0, 40 if i + 3 < len(cards) else 90, 0),
                            pad_m=(0, 15, 20 if i + 3 < len(cards) else 60, 15)))
    return [head] + rows


def ul(items):
    return '<ul>' + ''.join('<li>' + i + '</li>' for i in items) + '</ul>'


# ---------------------------------------------------------------- Media Buying
def media_buying(p):
    pk = p['packages']
    S = []
    S.append(section([
        col(60, [textbox('Media Buying', 'Paid ads run like an investment, not a posting schedule',
                         'I plan, launch and optimise your campaigns on Meta, Google, TikTok, Snapchat and LinkedIn as one plan, so your channels support each other instead of competing for the same budget. You work with me directly, from the first audit to every monthly report.', mb=20),
                 button('See the packages', '#packages'), button('Book a consultation', '/consultation/')],
            pad=(0, 40, 0, 0)),
        col(40, [text(ul([
            '<strong>Priced by your monthly ad budget</strong>, from $' + pk['min'] + ' a month',
            '<strong>Your ad spend goes straight to the platforms</strong>, never marked up',
            '<strong>Campaigns run in your own ad accounts</strong>, so the data stays yours',
            '<strong>One person on your account</strong>: me, with no hand-offs']), size=17)])]))
    S += three_cards('The real problem', "If this sounds familiar, the problem isn't your budget",
                     'Nothing decides between your channels. Each platform optimises toward its own idea of success, and nobody decides where the next dollar should go.',
                     [('fal fa-random', 'Every platform chases its own goal',
                       'Meta optimises toward its own conversions, Google bids on demand that already exists, and TikTok goes for the cheapest action. Each does its job; none decides which job matters most this month.'),
                      ('fal fa-chart-line', 'Costs creep up and nobody can say why',
                       'Cost per result rises quarter after quarter, every platform update changes what works, and the reports get prettier while the answers get thinner.'),
                      ('fal fa-filter', "Clicks arrive, customers don't",
                       "Traffic, impressions and leads go up on the dashboard, but sales or qualified conversations don't follow, and no spend can be traced to revenue.")],
                     bg=CARD)
    S.append(section([col(100, [textbox('The plain definition', 'What is media buying?',
                                        'Media buying is planning, buying and continuously optimising paid ad placements across platforms: where the budget goes, what the ads say, who sees them and what they are measured against. Done properly, it is a budget decision made on evidence, not a posting schedule. My job is not just to run ads; it is to find which dollar earns the most and move budget there first.',
                                        mb=0)])]))
    S += three_cards('How I run it', 'One plan, and a clear job for every channel', '',
                     [('fal fa-bullseye', 'One number decides',
                       'Every platform is judged against the same business number, such as cost per sale or cost per qualified lead, so budget moves on evidence instead of to whichever channel reports best.'),
                      ('fal fa-sitemap', 'A job for each channel',
                       'Google catches demand that already exists, Meta creates new demand, and TikTok tests the hooks the others will reuse. Each channel is measured on the job it was given.'),
                      ('fal fa-eye', 'Every decision visible',
                       'Tests, cuts and scale-ups show in a live dashboard you can open any time, so you can question a decision while it is still easy to reverse.')],
                     bg=CARD)
    S += three_cards('The platforms', 'Five platforms, chosen by where your customers are',
                     "The goal isn't to run all five. It's knowing which ones deserve your budget, and in what order.",
                     [('fab fa-google', 'Google: demand capture',
                       'Search, Shopping, Performance Max and YouTube for people who are already looking for what you sell.'),
                      ('fab fa-facebook-f', 'Meta: demand creation',
                       'Facebook and Instagram to reach new buyers, and to bring back the ones who showed interest.'),
                      ('fab fa-tiktok', 'TikTok: attention',
                       'Short videos that test hooks quickly and reach buyers before they start searching.'),
                      ('fab fa-snapchat-ghost', 'Snapchat: efficient reach',
                       'Reach younger audiences at a good cost, especially in Gulf markets.'),
                      ('fab fa-linkedin-in', 'LinkedIn: decision makers',
                       'Job title, company and industry targeting for B2B and high-ticket services.'),
                      ('fal fa-question-circle', 'Not sure where to start?',
                       'Tell me what you sell and who buys it, and I will recommend the first one or two platforms in a <a href="/consultation/">consultation</a>.')])
    S.append(section([
        col(50, [textbox('Deliverables', 'What you get every month', '', mb=10),
                 text(ul(['Campaign setup, with conversion tracking checked before any new budget is spent',
                          'Ongoing optimisation of bids, budgets, audiences and placements',
                          'Creative testing, with a clear keep-or-cut rule for every test',
                          'An interactive dashboard built around the numbers that matter to your business',
                          'A monthly report with my analysis and next steps',
                          'Direct contact with me, the person running your account']), size=17)], pad=(0, 30, 0, 0)),
        col(50, [textbox('The process', 'How we work together', '', mb=10),
                 feature('fal fa-search', '01. Audit and plan',
                         'I review your accounts, tracking and past results, agree one target number with you, and decide which channel gets which job.'),
                 feature('fal fa-rocket', '02. Launch',
                         'Campaigns go live in your own ad accounts, with conversion tracking verified first.'),
                 feature('fal fa-sliders-h', '03. Optimise',
                         'Budgets, audiences and creatives are adjusted on evidence: weak tests are cut, winners get more budget.'),
                 feature('fal fa-file-chart-line', '04. Report and decide',
                         'Every month you get the report, and we decide together what to keep, cut or scale next.')])],
        bg=CARD))
    S.append(section([col(100, [textbox('Pricing', 'What media buying costs',
                                        'My fee depends on your monthly ad budget, and every package lists exactly what is included. The ad budget itself is paid by you directly to the platforms.',
                                        center=True, mb=10)])], anchor='packages', pad=(90, 0, 20, 0),
                     pad_m=(60, 15, 10, 15)))
    cards = []
    for key, icon in (('focused', 'fal fa-compass'), ('expansion', 'fal fa-chart-network'), ('growth', 'fal fa-rocket')):
        c = pk[key]
        cards.append(col(33, [price(c['label'], c['html'], c['from'], '/ month', 'See the packages', c['url'], icon,
                                    c.get('ribbon', ''))], pad=(0, 15, 0, 15)))
    S.append(section(cards, pad=(10, 0, 20, 0), pad_m=(0, 15, 10, 15)))
    S.append(section([col(100, [text('<p>Spending more than $30,000 a month, or need something different? <a href="/consultation/">Book a consultation</a> and I will price it around your goal.</p>', center=True)])],
                     pad=(0, 0, 90, 0), pad_m=(0, 15, 60, 15)))
    S.append(section([col(100, [textbox('Terms, in plain language', "What you keep, and what you're signing up for", '', mb=10),
                                text(ul(['<strong>You own everything</strong>: ad accounts, pixels, audiences, creatives and data, during our work together and after it ends.',
                                         '<strong>Your ad spend is never marked up.</strong> You pay the platforms directly; my fee is separate and fixed by your budget level.',
                                         '<strong>You work with me directly.</strong> The person on your calls is the person making the decisions in your account.',
                                         '<strong>Prices are in US dollars</strong>, billed monthly.']), size=17)])],
                     bg=CARD))
    S.append(section([col(100, [textbox('Questions', 'What people ask about hiring a media buyer', '', mb=30),
                                faq([
        ('How much does it cost to hire a freelance media buyer?',
         'My fee is set by your monthly ad budget: from $' + pk['min'] + ' a month for a $1,000 budget up to $' + pk['max'] + ' a month for a $30,000 budget. All ' + str(pk['count']) + ' packages are listed on the <a href="' + pk['focused']['url'] + '">Focused</a>, <a href="' + pk['expansion']['url'] + '">Expansion</a> and <a href="' + pk['growth']['url'] + '">Growth</a> budget pages. Ad spend is separate and paid directly to the platforms.'),
        ('Which platforms do you run ads on?',
         'Meta (Facebook and Instagram), Google (Search, Shopping, Performance Max and YouTube), TikTok, Snapchat and LinkedIn. We pick the ones that match where your customers are.'),
        ('How fast will I see results?',
         'Early signals on audiences and creatives usually show within the first few weeks. A stable picture takes a full optimisation cycle, usually two to three months, because the platforms need conversion data to learn, and so do I.'),
        ('Do I keep my ad accounts and data?',
         'Yes. Campaigns run in your own ad accounts, through access you grant and can remove at any time, so the accounts, pixels, audiences and history always stay with your business.'),
        ('Who actually manages my account?',
         'I do. You work with me directly, with no hand-off to a junior buyer after you sign.'),
        ('What do you need from me to start?',
         'Access to your ad accounts and analytics, someone who can add tracking to your website if I cannot, your goals and margins, and any past results. I take it from there.'),
        ('Can you also make the ad creatives?',
         'Yes. I produce video ads in vertical, square and wide sizes; see <a href="/ad-videos/">Ad Videos</a>. Ad copy and creative testing are part of every package.'),
        ('Do you work with businesses in my industry?',
         'Very likely. See how I approach e-commerce, retail, restaurants, real estate, clinics, education, tourism, B2B, SaaS and professional services on the <a href="/industries/">Industries</a> page.'),
        ('What happens in the consultation?',
         'We go through your goals, what your ad spend brings in today and whether your tracking holds up. You leave knowing what I would change first and which package, if any, fits.')])])]))
    S.append(cta('Next step', "Let's look at your ad spend together",
                 'Tell me about your business and your goal. I will tell you honestly what I would do first.',
                 'Book a consultation', '/consultation/'))
    return S


# ---------------------------------------------------------------- Industries
INDUSTRIES = [
    ('ecommerce', 'fal fa-shopping-cart', 'Media buying for e-commerce brands',
     'For online stores the goal is profitable orders, not cheap clicks. I build campaigns around return on ad spend measured against your margins, use your product catalogue for dynamic ads, and bring back visitors and cart abandoners across Meta, Google, TikTok and Snapchat.',
     ['Catalogue and dynamic product ads', 'ROAS judged against your margins, not a generic target',
      'Retargeting by product viewed and cart value']),
    ('retail', 'fal fa-store', 'Media buying for retail and physical stores',
     'Shops need people through the door and calls, not only online sales. I combine location targeting around your branches, store-visit and call objectives, offers that can be tracked in store, and seasonal pushes such as Ramadan and end-of-year sales.',
     ['Radius targeting around each branch', 'Offers tracked with codes and calls',
      'Seasonal peaks planned weeks ahead']),
    ('food', 'fal fa-utensils', 'Media buying for restaurants and food brands',
     'Food is bought on impulse, on a phone, close to mealtime. Short videos, ads scheduled around meal hours, delivery-app links and offers that bring customers back do most of the work.',
     ['Ads scheduled around meal hours', 'Short video and UGC-style creatives',
      'Delivery-app traffic and repeat-order offers']),
    ('real-estate', 'fal fa-building', 'Media buying for real estate',
     'Property is a long, high-value decision. I run lead campaigns with qualifying questions on budget, area and timeline, retarget people who watched project videos, and pass leads to your sales team fast, because speed of follow-up decides many deals.',
     ['Lead forms that qualify budget and timing', 'Cost per qualified lead, not cost per lead',
      'Fast hand-off to your CRM or WhatsApp']),
    ('healthcare', 'fal fa-clinic-medical', 'Media buying for clinics and healthcare',
     'Clinics need booked appointments from people nearby, within the platforms\' rules for health ads. I focus on local searches for your treatments, trust-building video, and booking or call tracking, so you see the cost of each appointment.',
     ['Health advertising policies respected from the start', 'Cost per booked appointment',
      'Local search and map visibility']),
    ('education', 'fal fa-graduation-cap', 'Media buying for education and training',
     'Courses and schools sell on outcomes and timing. I plan campaigns around intake dates, use lead forms, webinars and open days for considered decisions, and stay in front of families and learners through a long research period.',
     ['Campaigns timed to intake dates', 'Lead forms, webinars and open days',
      'Retargeting through the research period']),
    ('tourism', 'fal fa-plane', 'Media buying for tourism and hotels',
     'Travel is planned weeks ahead and booked in a moment. I target by origin market and travel season, use video and carousels to sell the destination, and retarget people who looked at dates or packages.',
     ['Targeting by origin market and season', 'Video and carousel destination ads',
      'Retargeting people who checked dates or packages']),
    ('professional-services', 'fal fa-briefcase', 'Media buying for professional services',
     'Buyers of legal, financial, consulting and investment-migration services compare carefully before they call. I use Google Search for high-intent queries and LinkedIn or Meta with qualifying forms, and measure success in consultations booked, not form fills.',
     ['High-intent search campaigns', 'Qualifying questions before the call',
      'Cost per booked consultation']),
    ('b2b', 'fal fa-handshake', 'Media buying for B2B companies',
     'B2B deals involve several people and a long cycle. LinkedIn reaches the job titles that sign, Google captures active searches, and retargeting keeps you in front of the buying group until they are ready to talk.',
     ['Job-title and company targeting', 'Cost per qualified meeting',
      'Closed deals fed back from your CRM']),
    ('saas', 'fal fa-laptop-code', 'Media buying for SaaS and tech startups',
     'Startups need to learn fast on a limited budget. I run structured tests to find the channel and message that bring paying users, track trial-to-paid rather than sign-ups alone, and scale only what is proven.',
     ['Structured channel and message tests', 'Trial-to-paid tracking, not just sign-ups',
      'Scaling only what is proven']),
]


def industries(p):
    S = []
    links = ' · '.join('<a href="#' + a + '">' + (lambda x: x[0].upper() + x[1:])(t.replace('Media buying for ', '')) + '</a>'
                       for a, _, t, _, _ in INDUSTRIES)
    S.append(section([col(100, [textbox('Industries', 'Paid ads shaped around how your customers buy',
                                        'Every industry buys differently. A clinic needs booked appointments, a store needs profitable orders, a B2B firm needs qualified meetings. Here is how I set up media buying for each, and what I measure.',
                                        mb=10),
                                text('<p>' + links + '</p>', '#D9DAE3', size=15)])]))
    for i, (anchor, icon, title, answer, focus) in enumerate(INDUSTRIES):
        S.append(section([
            col(60, [textbox('', title, answer, size=30, mb=0)], pad=(0, 40, 0, 0)),
            col(40, [feature(icon, 'What I focus on', '</p>' + ul(focus) + '<p>')])],
            bg=CARD if i % 2 == 0 else None, anchor=anchor, pad=(70, 0, 70, 0), pad_m=(50, 15, 50, 15)))
    S.append(section([col(100, [textbox('Proof', 'Real reports, not promises',
                                        'My portfolio shows live performance dashboards, campaign plans and strategies from e-commerce stores, food and drink brands, fitness clubs, an automotive dealer and lead generation for high-value services.',
                                        mb=10),
                                button('Open my portfolio', '/portfolio/'), button('See media buying', '/media-buying/')])]))
    S.append(section([col(100, [textbox('Questions', 'What people ask about industry experience', '', mb=30), faq([
        ('Do you only work with these industries?',
         'No. These are the industries I am asked about most. If yours is not listed, the same approach applies: agree the one number that matters to your business, give each channel a job, and move budget on evidence.'),
        ('Which ad platform is best for my industry?',
         'It depends on how your customers buy. Google suits people already searching, Meta and TikTok suit products people discover, LinkedIn suits B2B and high-ticket services, and Snapchat reaches younger audiences, especially in the Gulf. Most businesses start with one or two.'),
        ('Do ad rules differ by industry?',
         'Yes. Health, finance, real estate, employment and some other categories have special rules on targeting and wording. I set campaigns up within those rules from the start so they are not rejected or limited later.'),
        ('Do you work with businesses outside my country?',
         'Yes. I work remotely with clients worldwide, in English and Arabic, and plan campaigns in the language your market buys in.')])])],
        bg=CARD))
    S.append(cta('Next step', 'Tell me about your business',
                 "I will tell you which platforms I would start with, what I would measure, and which package fits.",
                 'Book a consultation', '/consultation/'))
    return S


# ---------------------------------------------------------------- Ad Videos
def ad_videos(p):
    lib = p['videos']
    order = '/contact/?service=Ad%20Videos'
    S = []
    S.append(section([
        col(60, [textbox('Ad Videos', 'Ad videos that stop the scroll, with your product exactly right',
                         '15- or 30-second video ads made for the feed, delivered in vertical, square and wide sizes. You approve a storyboard before anything is made, and your product, logo and text stay exactly as they really are. Because I run paid ads every day, every video is built to be tested, not just watched.',
                         mb=20),
                 button('Watch the samples', '#samples'), button('See the packages', '#video-packages')],
            pad=(0, 40, 0, 0)),
        col(40, [text(ul(['<strong>A storyboard you approve</strong> before production starts',
                          '<strong>Vertical, square and wide sizes</strong> in every order',
                          '<strong>Two rounds of changes</strong>, and commercial use of the files is yours',
                          '<strong>From $70</strong> for one 15-second ad']), size=17)])]))
    S += three_cards('The problem', 'A good product, and an ad nobody stops for', '',
                     [('fal fa-image', 'Static ads get scrolled past',
                       'A still image sits in a feed full of video. People decide in the first second whether to stop, and movement is what earns that second.'),
                      ('fal fa-dollar-sign', 'Motion usually costs thousands',
                       'A studio video often runs into thousands per ad, with weeks of back and forth. Hard to justify when you need several versions to test.'),
                      ('fal fa-box-open', 'The product has to look exactly right',
                       'Generic video tools bend labels, invent logos and reshape packaging. In an ad, a product that looks almost right is wrong.')],
                     bg=CARD)
    S.append(section([col(100, [textbox('Samples', 'A look at the ads I make',
                                        'TV-style commercials, phone-style videos and product motion. These are sample ads made for fictional brands to show each style; your ad is made from your own product, logo and offer. Press play to watch, with sound.',
                                        mb=0)])], anchor='samples', pad=(90, 0, 20, 0), pad_m=(60, 15, 10, 15)))

    def grid(title, desc, keys, ratio, per_row, mobile):
        out = [section([col(100, [textbox('', title, desc, size=26, mb=0)])], pad=(30, 0, 10, 0), pad_m=(20, 15, 10, 15))]
        size = {2: 50, 3: 33, 4: 25}[per_row]
        for i in range(0, len(keys), per_row):
            cols = []
            for k in keys[i:i + per_row]:
                v = lib[k]
                cols.append(col(size, video(v, ratio, (v['brand'], v['what'])), mobile=mobile, pad=(0, 10, 0, 10)))
            out.append(section(cols, pad=(10, 0, 10, 0), pad_m=(0, 5, 0, 5)))
        return out

    S += grid('TV-style commercials', 'Story, voice-over and music, for YouTube and anywhere your ad plays full screen.',
              ['alderwick-tv', 'harbor-tv', 'summit-tv', 'burger-tv', 'lipstick-tv', 'realestate-tv'], '169', 3, 100)
    S += grid('Phone-style videos (UGC)', 'Looks filmed on a phone, for the feeds where people scroll past anything that looks like an ad.',
              ['summit-ugc', 'alderwick-ugc', 'harbor-ugc', 'orela-ugc', 'kiln-ugc', 'travel-ugc'], '916', 3, 50)
    S += grid('Product motion', 'Your product and exact wording at a fast pace, made to work with the sound off.',
              ['kiln-vertical', 'orela-vertical', 'northpace-vertical', 'forgeline-vertical', 'mistwell-vertical',
               'travo-vertical', 'tumble-vertical', 'flowtally-vertical'], '916', 4, 50)
    S.append(section([col(100, [text('<p>Every order comes in three sizes. Here is one ad laid out for each placement: '
                                     '<a href="' + lib['northpace-vertical']['url'] + '" target="_blank" rel="noopener">9:16 vertical</a>, '
                                     '<a href="' + lib['northpace-square']['url'] + '" target="_blank" rel="noopener">1:1 square</a> and '
                                     '<a href="' + lib['northpace-wide']['url'] + '" target="_blank" rel="noopener">16:9 wide</a>.</p>',
                                     '#D9DAE3', center=True, size=15)])], pad=(20, 0, 90, 0), pad_m=(10, 15, 60, 15)))
    S.append(section([
        col(50, [textbox('How it works', 'From request to finished files', '', mb=10),
                 feature('fal fa-paper-plane', '01. Choose a package and send a request',
                         'Pick a package below and send the short form. I reply with a secure payment link.'),
                 feature('fal fa-clipboard-list', '02. Send a five-minute brief',
                         'Your logo, a few product photos and what the ad should say. No call needed.'),
                 feature('fal fa-images', '03. Approve the storyboard',
                         'You see the frames, the hook and the on-screen text before production starts.'),
                 feature('fal fa-film', '04. Get your videos',
                         'Vertical, square and wide files, usually within a few business days of the brief, with two rounds of changes.')],
            pad=(0, 30, 0, 0)),
        col(50, [textbox('Why me', 'Made by someone who runs paid ads', '', mb=10),
                 feature('fal fa-mobile', 'Built for the feed, not the showreel',
                         'The hook lands in the first second, captions carry the message with the sound off, and each size respects its placement\'s safe zones.'),
                 feature('fal fa-check-circle', 'Your product, text and logo stay exact',
                         'Scenes and movement are produced digitally, while your real product photos, logo and words are placed as they are, never redrawn.'),
                 feature('fal fa-expand-arrows', 'Every placement in one order',
                         'Vertical for Reels, Stories, TikTok and Shorts, square for feeds, wide for YouTube and in-stream placements.'),
                 feature('fal fa-language', 'On-screen text in your buyers\' language',
                         'English, Arabic or another language your buyers read, set properly in its own script.')])],
        bg=CARD))
    S.append(section([col(100, [textbox('Packages', 'Start with one ad, or keep fresh ones coming',
                                        'Prices in US dollars. You pay by secure link before production starts, and the brief follows straight after. It costs less than a studio shoot because there is no crew or filming day.',
                                        center=True, mb=10)])], anchor='video-packages', pad=(90, 0, 20, 0),
                     pad_m=(60, 15, 10, 15)))
    S.append(section([
        col(33, [price('One Ad Video', ul(['15 seconds, one-time', 'or $120 for 30 seconds', 'A storyboard you approve first',
                                           'Vertical, square and wide sizes', 'Two rounds of changes']),
                       70, 'one-time', 'Request this video', order, 'fal fa-film')], pad=(0, 15, 0, 15)),
        col(33, [price('Ad Video Pack', ul(['Three 15-second videos', 'or $275 with 30-second videos',
                                            'Each on a different selling angle', 'Six static ads from the same visuals',
                                            'Two rounds of changes on each']),
                       160, 'one-time', 'Request the pack', order, 'fal fa-layer-group', 'Best for testing')],
            pad=(0, 15, 0, 15)),
        col(33, [price('Monthly Ad Videos', ul(['Eight 15-second videos a month', 'or $600 with 30-second videos',
                                                'Twelve static ads a month', 'Planned around what works in your account',
                                                'Stop before any new month']),
                       350, '/ month', 'Start monthly videos', order, 'fal fa-sync')], pad=(0, 15, 0, 15))],
        pad=(10, 0, 90, 0), pad_m=(0, 15, 60, 15)))
    S.append(section([col(100, [textbox('Questions', 'What people ask about ad videos', '', mb=30), faq([
        ('Will my product look like the real one?',
         'Yes. Product shots start from your own photos and your logo from your files. They are placed rather than redrawn, and you check every frame in the storyboard first.'),
        ("What if I don't like the storyboard or the video?",
         'Ask for changes at the storyboard stage, before production starts. After delivery, each video includes two rounds of changes.'),
        ('Who owns the finished videos?',
         'Commercial use of the finished files is yours. Run them on any ad platform, your website or your social accounts.'),
        ('What do you need from me?',
         'Your logo, a few product photos and a short brief about the offer and who it is for. The brief takes about five minutes.'),
        ('Which styles can I choose from?',
         'TV-style commercials, phone-style videos and product motion. Pick one in your brief, or ask me to recommend what suits your product and where the ad will run.'),
        ('Who appears in the phone-style videos?',
         'Your team or your customers if you have footage, or a digital presenter made for the ad. Presenters show the product and do not claim to be customers. Customer stories use your real customers\' words, with their permission.'),
        ('Which sizes and platforms do I get?',
         'Every video comes in 9:16 vertical, 1:1 square and 16:9 wide, which covers Meta, TikTok, Snapchat, YouTube, LinkedIn and Google placements.'),
        ('How long does it take?',
         'Usually a few business days from receiving your brief, with the storyboard coming first.'),
        ('Can you also run the ads?',
         'Yes. Running the campaigns is a separate service; see <a href="/media-buying/">Media Buying</a>. If you run them yourself, test each video against the others with the same budget and audience.')])])]))
    S.append(cta('Next step', 'Ready for an ad people stop for?',
                 'Choose a package and send the short form. I reply with a payment link, and your brief can go out the same day.',
                 'Request your video', order))
    return S


def flush_top(sections):
    first = sections[0]['settings']
    first['padding']['top'] = '0'
    first['padding_mobile']['top'] = '0'
    return sections


if __name__ == '__main__':
    params = json.load(open(sys.argv[1]))
    out = {k: flush_top(f(params)) for k, f in
           (('media-buying', media_buying), ('industries', industries), ('ad-videos', ad_videos))}
    json.dump(out, open(sys.argv[2], 'w'))
    for k, v in out.items():
        print(k, len(json.dumps(v)), 'bytes,', len(v), 'sections')
