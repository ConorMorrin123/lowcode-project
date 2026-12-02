# Week 6 — UI Review (Nielsen's 10 usability heuristics)

Reviewed by: <Conor Morrin>    Date: <02/12/26>

App reviewed: Band Finder (`bandfinder/`, running on `bandfinder2.db`)

## How to score

| Score | Meaning |
|---|---|
| 1 | Not done at all: a real problem for users |
| 2 | Poor: works badly in most places |
| 3 | OK: works in some places, not others |
| 4 | Good: works almost everywhere, small gaps |
| 5 | Excellent: nothing to fix |

## Scores

| Heuristic | What to check on your app | Score (1-5) | What I found on my webpage | What I will change |
|---|---|---|---|---|
| Visibility of system status | Does anything confirm a task was saved? | 3 | When you create a profile, a green pop-up bar with the message "Your profile has been saved." appears. | Make the font a little more stand out. Mayke the colour  brighter to stand out more. |

| Match to the real world | Is the language yours or the database's? | 3 | The nav bar has diffrent words to the tables which is clear.  | 'New post' does not really sound right for a navigation bar. Maybe Something like 'Forum' or 'Posting Forum' or something catchy like 'Find Your Musicians!' |

| User control and freedom | Can you cancel out of a form? | 1 | When making a new post there is not previous button to get back to the main forum page. The user would have to use the browser buttons to navigate. | Will had a 'Previous' button for better navigation. |

| Consistency and standards | Do all buttons look and behave alike? | 4 | Most of the buttons behave the saem. The only one that is differnet is the 'Comment' button under Users posts. They have have a hoover that makes the button feel more weighty | I will make more of the buttons like this to have a bit more weight ot them. I also want to have more 'Are you sure?' points on the page. Like when you delete a post.|

| Error prevention | Can you submit an empty form? | 3 | Yes, the feilds are required dont allow you to progress when attempting to post. But the page does not specify what is wrong for the user. It only displays a simple error message for the first found error. e.g 'title needed' while description also needs to be entered.  | Will have more error handling to explain to the users all the information that is needed. |

| Recognition over recall | Do you have to remember ids? | 5 | Previously typed information is saved after an error is deiplayed | Will have to test more as the page develops. |

| Flexibility and efficiency | Any shortcut for frequent actions? | 2 | The only shortcut on the base page is having the 'New Post' button in the nav bar and on the 'Posts' page. | Will have to think of natural short cuts to add the page. |

| Aesthetic and minimalist design | Is anything on screen not earning its place? | 5 | Everything is well placed and has good spacing. | I will be updating the overall asthetic of the page so I will be cautious of how the space is used up. |

| Recover from errors | Is the error message actionable? | 3 | The error messages are quite basic and dont tell a huge amount of information but enough to get by. | I will be looking to improve the visability and the content of the error messages on the page. |

| Help and documentation | Is any needed? | 1 | There is no help inforamtion availble on the page currently. | I may look to add this near the end of the development once I am happy with the full package. |

**Total:** _30__ / 50

## The three changes I will make first

1. Overall more pleasing aesthetic.
2. Error handling messages being more informative and visable.
3. Navigation and usability.
