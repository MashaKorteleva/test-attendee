# Maria's Tacos: technical foundations workshop

You will add a restaurant rating feature to a working app, one layer at a time.

## Start
1. Click **Use this template**, then **Create a new repository**.
2. In your new repo click **Code**, then **Codespaces**, then **Create codespace on main**.
3. Wait about a minute. Open the **Ports** tab at the bottom and click the globe icon next to port `8000`. Swagger is at `/docs`.
   If the page shows an error, run `bash .devcontainer/start.sh` in the terminal and reload.

## The feature
Customers rate a restaurant from 1 to 5 stars. One rating per customer per restaurant.
The restaurant page shows the average and the number of ratings.

## The four steps
| Step | Layer | File |
|------|-------|------|
| 1 | Service (the rules) | `ratings.py` |
| 2 | Database | `db.py` |
| 3 | API | `main.py` |
| 4 | Front end | `static/index.html` |

Check your progress any time: `python check.py`

## The contract (everyone builds the same thing)
- `POST /restaurants/{name}/ratings` with `{"customer": "Anna", "stars": 4}`: returns 201, or 409 if that customer already rated, 422 for bad stars, 404 for an unknown restaurant.
- `GET /restaurants/{name}/ratings`: returns `{"restaurant": "...", "average": 4.3, "count": 3}`.
- Table `ratings`: `id`, `restaurant_id`, `customer`, `stars`, unique on (`restaurant_id`, `customer`).
- The restaurant page has an element with `id="ratingBox"`.

## Stuck?
Each step has a solution branch: `step-1-service`, `step-2-database`, `step-3-api`, `step-4-frontend`.
Each one includes the steps before it. 
To copy one solution file into your copy, first run this once:
`git remote add template https://github.com/MashaKorteleva/maria-tacos-workshop.git && git fetch template`

Then copy a file, for example: `git checkout template/step-2-database -- db.py`

## Seeing the database
Click `tacos.db` in the file list. The SQLite viewer shows the tables and rows.
