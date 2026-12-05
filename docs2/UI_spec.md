## UI specification

**Keep all existing routes, form action
attributes and form field name attributes exactly as they are.** 

- UI refresh, I want a Spotify/Garage Band liek asthetic for the page.
- Error handling. Currently when I dont fill in either title and description, the error only displays for title even though description is empty also. I want all possible errors to be captured and displayed to the user in red text beneath each box where the error has come from. Bold the important words.
- Rename tne 'New post' in navigation to 'Forum'
- Create a Dark/light mode switch located in teh top right, left of the user name.
- Mobile-first: one column under 640px, two above
- Tailwind CSS utility classes
- Semantic landmarks: header, nav, main, footer
- Every input has a <label for=...>
- Status shown as a pill, with TEXT as well as colour. Status must be indicated by text as well as colour.
- One visually distinct primary action per screen
- Visible focus on every interactive element
- Body text contrast at least 4.5:1
- Irish colour scheme instead of the Spotify green and black. Keep the Spotify-like layout (rounded buttons, cards, forum), but the bright green and black (in dark mode) made it look too much like Spotify. As it is an Irish page, use the colours of the Irish flag: green (#169B62) as the main colour, white, and orange (#FF883E) for the main action button and highlights. Dark mode uses a deep bottle green instead of pure black, and light mode uses a soft cream page with white cards. A thin green, white and orange stripe runs across the top of every page.
