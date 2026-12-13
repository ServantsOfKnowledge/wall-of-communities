"""Hand-picked list of open-knowledge communities for the Wall. Writes data/communities.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city level (or country/state level where APPROX says so). Founded is left blank where not checked.
Event months are the usual month. Wikidata and OpenStreetMap add every other affiliate and group weekly
(tools/world.py and tools/osm.py in GitHub Actions); this list is for the ones worth a card.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

EDIT = E('Edit-a-thons, photo walks and training for newcomers', 'volunteer')
MAP = E('Mapathons: map your area with them', 'volunteer')
CODE = E('Meetups and sprints: contribute code, docs or translations', 'volunteer')
WLM = E('Wiki Loves Monuments photo contest', 'festival', 9, None, 'https://www.wikilovesmonuments.org')

A = [
 # South Asia
 ('cis-a2k', 'Centre for Internet and Society, Access to Knowledge', 'open', 'Bengaluru', 'India', SA, 12.9716, 77.5946, 2008, 'https://cis-india.org',
  'A Bengaluru research centre whose Access to Knowledge programme trains Wikimedians and libraries in Indian languages.', [EDIT, E('Indian-language Wikisource and Wikipedia projects', 'online')]),
 ('sanchaya', 'Sanchaya', 'foss', 'Bengaluru', 'India', SA, 12.9716, 77.5946, None, 'https://sanchaya.org',
  'Kannada volunteers who build open-source tools, fonts and digital archives for Kannada.', [CODE, E('Open digital archives online', 'online')]),
 ('fsmk', 'Free Software Movement Karnataka', 'foss', 'Bengaluru', 'India', SA, 12.9716, 77.5946, None, 'https://fsmk.org',
  'Student and worker groups across Karnataka who teach and use free software, with camps for college students.', [CODE, E('Free software camps for students', 'festival')]),
 ('hasgeek', 'Hasgeek', 'foss', 'Bengaluru', 'India', SA, 12.9716, 77.5946, 2010, 'https://hasgeek.com',
  'Community-run technology conferences and meetups such as Rootconf and The Fifth Elephant.', [E('Talks and meetups through the year', 'open')]),
 ('swecha', 'Swecha', 'foss', 'Hyderabad', 'India', SA, 17.3850, 78.4867, 2005, 'https://swecha.org',
  'A free software movement in Telangana and Andhra Pradesh that works on Telugu computing and runs student camps.', [CODE, E('Summer camps for students', 'festival')]),
 ('fsmi', 'Free Software Movement of India', 'foss', 'Hyderabad', 'India', SA, 17.3850, 78.4867, 2010, 'https://fsmi.in',
  'A national coalition of regional free software movements across India.', [CODE]),
 ('smc', 'Swathanthra Malayalam Computing', 'foss', 'Kerala', 'India', SA, 10.8505, 76.2711, 2001, 'https://smc.org.in',
  'Volunteers who make free Malayalam fonts, input tools and spell checkers.', [CODE, E('Fonts and tools to download', 'online')]),
 ('sflc-in', 'SFLC.in', 'open', 'New Delhi', 'India', SA, 28.6139, 77.2090, 2010, 'https://sflc.in',
  'A legal services organisation for free software and digital rights in India.', [E('Reports and trackers online', 'online')]),
 ('wbwug', 'West Bengal Wikimedians User Group', 'usergroup', 'Kolkata', 'India', SA, 22.5726, 88.3639, None, 'https://meta.wikimedia.org/wiki/West_Bengal_Wikimedians_User_Group',
  'Bengali and other West Bengal Wikimedians who run edit-a-thons, photo walks and Wikisource work.', [EDIT]),
 ('odia', 'Odia Wikimedians User Group', 'usergroup', 'Bhubaneswar', 'India', SA, 20.2961, 85.8245, None, 'https://meta.wikimedia.org/wiki/Odia_Wikimedians_User_Group',
  'Writers and volunteers growing Odia Wikipedia, Wikisource and Wiktionary.', [EDIT]),
 ('punjabi', 'Punjabi Wikimedians', 'usergroup', 'Punjab', 'India', SA, 31.1471, 75.3412, None, 'https://meta.wikimedia.org/wiki/Punjabi_Wikimedians',
  'Volunteers writing Punjabi Wikipedia and digitising Punjabi books on Wikisource.', [EDIT]),
 ('osm-in', 'OpenStreetMap India', 'osm', 'India', 'India', SA, 22.0, 79.0, None, 'https://openstreetmap.in',
  'Mappers across India who map villages, cities and roads on OpenStreetMap and keep India’s boundaries as India sees them.', [MAP]),
 ('wmbd', 'Wikimedia Bangladesh', 'chapter', 'Dhaka', 'Bangladesh', SA, 23.8103, 90.4125, 2014, 'https://wikimedia.org.bd',
  'The Bangladeshi chapter, behind Bengali Wikipedia events and the Wiki Loves Monuments contest in Bangladesh.', [EDIT, WLM]),
 # East and Southeast Asia
 ('g0v', 'g0v', 'open', 'Taipei', 'Taiwan', EA, 25.0330, 121.5654, 2012, 'https://g0v.tw',
  'A civic-tech community that rebuilds government data and services in the open, at hackathons every two months.', [E('Hackathons every two months', 'open')]),
 ('wmtw', 'Wikimedia Taiwan', 'chapter', 'Taipei', 'Taiwan', EA, 25.0330, 121.5654, 2007, 'https://wikimedia.tw',
  'The Taiwanese chapter, for Chinese and Taiwanese-language Wikipedia.', [EDIT]),
 ('wmhk', 'Wikimedia Hong Kong', 'chapter', 'Hong Kong', 'Hong Kong', EA, 22.3193, 114.1694, 2008, 'https://wikimedia.hk',
  'The Hong Kong chapter, with Cantonese and Chinese Wikipedia editors.', [EDIT]),
 ('wmid', 'Wikimedia Indonesia', 'chapter', 'Jakarta', 'Indonesia', EA, -6.2088, 106.8456, 2008, 'https://wikimedia.or.id',
  'The Indonesian chapter, working on Wikipedia in Indonesian and in regional languages such as Javanese, Sundanese and Balinese.', [EDIT, WLM]),
 ('wmkr', 'Wikimedia Korea', 'chapter', 'Seoul', 'South Korea', EA, 37.5665, 126.9780, None, 'https://wikimedia.kr',
  'The Korean chapter, for Korean Wikipedia and its editors.', [EDIT]),
 # Europe
 ('wmde', 'Wikimedia Deutschland', 'chapter', 'Berlin', 'Germany', EU, 52.5200, 13.4050, 2004, 'https://www.wikimedia.de',
  'The German chapter and the largest, home of the team that builds Wikidata.', [EDIT, E('Wikidata online', 'online', u='https://www.wikidata.org')]),
 ('wmfr', 'Wikimédia France', 'chapter', 'Paris', 'France', EU, 48.8566, 2.3522, 2004, 'https://www.wikimedia.fr',
  'The French chapter, working with museums, libraries and schools across France.', [EDIT, WLM]),
 ('wmuk', 'Wikimedia UK', 'chapter', 'London', 'United Kingdom', EU, 51.5074, -0.1278, 2008, 'https://wikimedia.org.uk',
  'The UK chapter, which places Wikimedians in residence at museums, libraries and universities.', [EDIT]),
 ('wmit', 'Wikimedia Italia', 'chapter', 'Milan', 'Italy', EU, 45.4642, 9.1900, 2005, 'https://www.wikimedia.it',
  'The Italian chapter, which is also Italy’s OpenStreetMap local chapter.', [EDIT, MAP, WLM]),
 ('wmpl', 'Wikimedia Polska', 'chapter', 'Warsaw', 'Poland', EU, 52.2297, 21.0122, 2005, 'https://wikimedia.pl',
  'The Polish chapter, for Polish Wikipedia and Wiki Loves Monuments in Poland.', [EDIT, WLM]),
 ('wmnl', 'Wikimedia Nederland', 'chapter', 'Utrecht', 'Netherlands', EU, 52.0907, 5.1214, 2006, 'https://wikimedia.nl',
  'The Dutch chapter, where the Wiki Loves Monuments photo contest began.', [EDIT, WLM]),
 ('wmse', 'Wikimedia Sverige', 'chapter', 'Stockholm', 'Sweden', EU, 59.3293, 18.0686, 2007, 'https://wikimedia.se',
  'The Swedish chapter, with open-data work for museums and archives.', [EDIT]),
 ('wmat', 'Wikimedia Österreich', 'chapter', 'Vienna', 'Austria', EU, 48.2082, 16.3738, 2008, 'https://www.wikimedia.at',
  'The Austrian chapter, for German-language Wikipedia in Austria.', [EDIT]),
 ('wmch', 'Wikimedia CH', 'chapter', 'Switzerland', 'Switzerland', EU, 46.8182, 8.2275, 2006, 'https://wikimedia.ch',
  'The Swiss chapter, working in German, French, Italian and Romansh.', [EDIT]),
 ('wmes', 'Wikimedia España', 'chapter', 'Madrid', 'Spain', EU, 40.4168, -3.7038, 2011, 'https://www.wikimedia.es',
  'The Spanish chapter, for Wikipedia in Spanish and the other languages of Spain.', [EDIT]),
 ('wmua', 'Wikimedia Ukraine', 'chapter', 'Kyiv', 'Ukraine', EU, 50.4501, 30.5234, 2009, 'https://wikimedia.org.ua',
  'The Ukrainian chapter, which kept editing and photographing heritage through the war.', [EDIT, WLM]),
 ('amical', 'Amical Wikimedia', 'thematic', 'Barcelona', 'Spain', EU, 41.3874, 2.1686, 2008, 'https://www.wikimedia.cat',
  'A thematic organisation for the Catalan language and culture on Wikipedia.', [EDIT]),
 ('osm-fr', 'OpenStreetMap France', 'osm', 'Paris', 'France', EU, 48.8566, 2.3522, None, 'https://www.openstreetmap.fr',
  'The French OpenStreetMap association and local chapter, which runs map servers and local mapping parties.', [MAP]),
 ('osmf', 'OpenStreetMap Foundation', 'osm', 'United Kingdom', 'United Kingdom', EU, 54.0, -2.0, 2006, 'https://osmfoundation.org',
  'The non-profit that keeps OpenStreetMap’s servers and data running, with local chapters around the world.', [MAP, E('Edit the map online', 'online', u='https://www.openstreetmap.org')]),
 ('fsfe', 'Free Software Foundation Europe', 'foss', 'Berlin', 'Germany', EU, 52.5200, 13.4050, 2001, 'https://fsfe.org',
  'Campaigns for free software in Europe, such as “Public Money? Public Code!”.', [CODE]),
 ('okfn', 'Open Knowledge Foundation', 'open', 'London', 'United Kingdom', EU, 51.5074, -0.1278, 2004, 'https://okfn.org',
  'Works for open data and open knowledge, and makes the CKAN data portal software that many governments use.', [E('Open Data Day events', 'festival', 3, None, 'https://opendataday.org')]),
 ('kde', 'KDE', 'foss', 'Berlin', 'Germany', EU, 52.5200, 13.4050, 1996, 'https://kde.org',
  'A worldwide community that makes the Plasma desktop and free apps such as Krita and Kdenlive.', [CODE, E('Akademy, the yearly KDE conference', 'festival')]),
 ('tdf', 'The Document Foundation', 'foss', 'Berlin', 'Germany', EU, 52.5200, 13.4050, 2010, 'https://www.documentfoundation.org',
  'The community home of LibreOffice, the free office suite.', [CODE, E('Translate LibreOffice into your language', 'volunteer')]),
 ('blender', 'Blender Foundation', 'foss', 'Amsterdam', 'Netherlands', EU, 52.3676, 4.9041, 2002, 'https://www.blender.org',
  'Keeps Blender, the free 3D software, and makes open films with it.', [CODE, E('Blender Conference', 'festival', 10)]),
 ('videolan', 'VideoLAN', 'foss', 'Paris', 'France', EU, 48.8566, 2.3522, 1996, 'https://www.videolan.org',
  'Volunteers who make VLC, the free media player that plays almost anything.', [CODE]),
 ('framasoft', 'Framasoft', 'foss', 'Lyon', 'France', EU, 45.7640, 4.8357, 2004, 'https://framasoft.org',
  'A French association that runs free, ad-free alternatives to big web services.', [CODE]),
 # Africa and the Middle East
 ('kibera', 'Map Kibera', 'osm', 'Nairobi', 'Kenya', AF, -1.3133, 36.7876, 2009, 'https://www.mapkibera.org',
  'Young people from Kibera who mapped their own neighbourhood on OpenStreetMap.', [MAP]),
 ('ushahidi', 'Ushahidi', 'open', 'Nairobi', 'Kenya', AF, -1.2921, 36.8219, 2008, 'https://www.ushahidi.com',
  'Free crowd-mapping software, used in crises and elections around the world.', [CODE]),
 ('wmza', 'Wikimedia South Africa', 'chapter', 'Johannesburg', 'South Africa', AF, -26.2041, 28.0473, 2012, 'https://wikimedia.org.za',
  'The South African chapter, for Wikipedia in English, Afrikaans, isiZulu, isiXhosa and other South African languages.', [EDIT]),
 ('wmil', 'Wikimedia Israel', 'chapter', 'Tel Aviv', 'Israel', AF, 32.0853, 34.7818, 2007, 'https://www.wikimedia.org.il',
  'The Israeli chapter, for Hebrew and Arabic Wikipedia, with education work in schools.', [EDIT]),
 ('wmam', 'Wikimedia Armenia', 'chapter', 'Yerevan', 'Armenia', AF, 40.1792, 44.4991, 2013, 'https://wikimedia.am',
  'The Armenian chapter, with Wiki camps and clubs for young editors.', [EDIT]),
 # North America
 ('wmf', 'Wikimedia Foundation', 'chapter', 'San Francisco', 'United States', NA, 37.7749, -122.4194, 2003, 'https://wikimediafoundation.org',
  'The non-profit that hosts Wikipedia, Wikidata, Wikimedia Commons and their sister projects.', [EDIT, E('Wikimania, the yearly Wikimedia conference', 'festival', 8, None, 'https://wikimania.wikimedia.org')]),
 ('fsf', 'Free Software Foundation', 'foss', 'Boston', 'United States', NA, 42.3601, -71.0589, 1985, 'https://www.fsf.org',
  'Founded by Richard Stallman to support the GNU project and software freedom.', [CODE, E('LibrePlanet conference', 'festival', 3)]),
 ('cc', 'Creative Commons', 'open', 'Mountain View', 'United States', NA, 37.3861, -122.0839, 2001, 'https://creativecommons.org',
  'Makes the free licences used by Wikipedia, open textbooks and millions of photos, with chapters in many countries.', [E('CC Global Network chapters', 'volunteer')]),
 ('mozilla', 'Mozilla Foundation', 'foss', 'San Francisco', 'United States', NA, 37.7749, -122.4194, 2003, 'https://foundation.mozilla.org',
  'The non-profit behind Firefox, with volunteer communities who translate and test it.', [CODE, E('Common Voice: donate your voice in your language', 'volunteer', u='https://commonvoice.mozilla.org')]),
 ('hot', 'Humanitarian OpenStreetMap Team', 'osm', 'Washington, D.C.', 'United States', NA, 38.9072, -77.0369, 2010, 'https://www.hotosm.org',
  'Volunteers who map places hit by disasters and places missing from maps, on OpenStreetMap.', [MAP, E('Tasking Manager: map from home', 'online', u='https://tasks.hotosm.org')]),
 ('sfc', 'Software Freedom Conservancy', 'foss', 'New York', 'United States', NA, 40.7128, -74.0060, 2006, 'https://sfconservancy.org',
  'A home for free software projects such as Git, and for Outreachy internships.', [CODE]),
 ('af', 'Art+Feminism', 'usergroup', 'New York', 'United States', NA, 40.7128, -74.0060, 2014, 'https://artandfeminism.org',
  'Runs edit-a-thons around the world to write women and the arts into Wikipedia.', [E('Edit-a-thons around International Women’s Day', 'festival', 3)]),
 # Latin America
 ('wmar', 'Wikimedia Argentina', 'chapter', 'Buenos Aires', 'Argentina', LA, -34.6037, -58.3816, 2007, 'https://wikimedia.org.ar',
  'The Argentine chapter, with education and Indigenous-language projects.', [EDIT, WLM]),
 ('wmmx', 'Wikimedia México', 'chapter', 'Mexico City', 'Mexico', LA, 19.4326, -99.1332, 2011, 'https://mx.wikimedia.org',
  'The Mexican chapter, working with Spanish and Indigenous languages of Mexico.', [EDIT, WLM]),
 ('wmcl', 'Wikimedia Chile', 'chapter', 'Santiago', 'Chile', LA, -33.4489, -70.6693, 2011, 'https://www.wikimediachile.cl',
  'The Chilean chapter, with heritage and education projects.', [EDIT, WLM]),
 # Oceania
 ('wmau', 'Wikimedia Australia', 'chapter', 'Australia', 'Australia', OC, -25.2744, 133.7751, None, 'https://wikimedia.org.au',
  'The Australian chapter, working with libraries, museums and First Nations communities.', [EDIT]),
]

# Run by a government or public body; everything here is a non-profit or a volunteer group.
GOV = set()

# Days when open-knowledge communities gather everywhere.
DAYS = [
 E('Public Domain Day (1 January): a new year of works free to all', 'day', 1),
 E('Wikipedia Day (15 January)', 'day', 1),
 E('#1Lib1Ref: librarians add citations to Wikipedia', 'day', 1, None, 'https://meta.wikimedia.org/wiki/The_Wikipedia_Library/1Lib1Ref'),
 E('FOSDEM, the free software meeting in Brussels', 'day', 2, None, 'https://fosdem.org'),
 E('International Mother Language Day (21 February)', 'day', 2),
 E('Open Data Day', 'day', 3, None, 'https://opendataday.org'),
 E('Document Freedom Day (last Wednesday of March)', 'day', 3),
 E('Wikimania, the yearly Wikimedia conference', 'day', 8, None, 'https://wikimania.wikimedia.org'),
 E('Wiki Loves Monuments: photograph your heritage', 'day', 9, None, 'https://www.wikilovesmonuments.org'),
 E('Software Freedom Day (third Saturday of September)', 'day', 9),
 E('Hacktoberfest: contribute to open source', 'day', 10),
 E('International Open Access Week', 'day', 10, None, 'https://www.openaccessweek.org'),
 E('Wikidata’s birthday (29 October)', 'day', 10),
 E('OSM Geography Awareness Week: mapathons', 'day', 11),
]

# One thing each community gave the world: the Milestones deck, Community of the day and the back of each card.
TREASURE = {
    'wmf': 'Wikipedia: tens of millions of articles in more than 300 languages, written by volunteers.',
    'wmde': 'Wikidata, the free knowledge base this map is built from, started here in 2012.',
    'wmnl': 'Wiki Loves Monuments, now the world’s largest photo contest, which began in the Netherlands in 2010.',
    'fsf': 'The GNU General Public License, first published in 1989.',
    'cc': 'The Creative Commons licences, first released in 2002.',
    'osmf': 'The map itself: started in 2004 and drawn by volunteers, free for anyone to use.',
    'kibera': 'The first free public map of Kibera, which most maps showed as a blank space.',
    'ushahidi': 'Built in a few days in 2008 to map reports of violence after Kenya’s election.',
    'hot': 'A map of Haiti drawn by volunteers in the days after the 2010 earthquake, used by rescuers.',
    'g0v': 'Change a “gov” to “g0v” in a Taiwanese government web address to see the community’s open version.',
    'blender': 'Blender itself, freed in 2002 after the community raised €100,000 to buy and release its code.',
    'tdf': 'LibreOffice, forked from OpenOffice.org by its community in 2010.',
    'videolan': 'VLC, the traffic-cone media player, which began as a student project in Paris.',
    'smc': 'Free Malayalam fonts such as Manjari, used across Kerala.',
    'amical': 'Catalan Wikipedia, one of the very first Wikipedias after English, in 2001.',
    'mozilla': 'Common Voice, a free collection of voices in more than 100 languages for speech technology.',
}

APPROX = {'smc': 'state', 'punjabi': 'state', 'osm-in': 'country', 'osmf': 'country', 'wmch': 'country', 'wmau': 'country'}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    assert not (set(APPROX) - set(ids)), set(APPROX) - set(ids)
    for r in rows:
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'communities': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'communities', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/communities.json')
