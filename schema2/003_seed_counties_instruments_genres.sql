-- Band Finder: the starting fixed lists.
-- Counties never change. An admin can add more instruments and genres later.

INSERT INTO county (county_name) VALUES
    ('Antrim'), ('Armagh'), ('Carlow'), ('Cavan'), ('Clare'), ('Cork'),
    ('Derry'), ('Donegal'), ('Down'), ('Dublin'), ('Fermanagh'), ('Galway'),
    ('Kerry'), ('Kildare'), ('Kilkenny'), ('Laois'), ('Leitrim'), ('Limerick'),
    ('Longford'), ('Louth'), ('Mayo'), ('Meath'), ('Monaghan'), ('Offaly'),
    ('Roscommon'), ('Sligo'), ('Tipperary'), ('Tyrone'), ('Waterford'),
    ('Westmeath'), ('Wexford'), ('Wicklow');

INSERT INTO instrument (instrument_name) VALUES
    ('Vocals'), ('Guitar'), ('Bass'), ('Drums'), ('Keyboard'), ('Piano'),
    ('Violin / Fiddle'), ('Cello'), ('Saxophone'), ('Trumpet'), ('Trombone'),
    ('Flute'), ('Tin Whistle'), ('Uilleann Pipes'), ('Bodhrán'), ('Banjo'),
    ('Mandolin'), ('Accordion'), ('Harmonica'), ('DJ / Turntables');

INSERT INTO genre (genre_name) VALUES
    ('Alternative'), ('Blues'), ('Classical'), ('Country'), ('Electronic'),
    ('Folk'), ('Funk'), ('Hip-Hop'), ('Indie'), ('Irish Traditional'), ('Jazz'),
    ('Metal'), ('Pop'), ('Punk'), ('R&B / Soul'), ('Reggae'), ('Rock');
