# Layers in detail

## app

Everything that concerns the application as a whole. It has no slices, only segments, and the usual ones are:

- `entrypoint`: the code that starts the application
- `routes`: the router configuration, which maps routes to page slices
- `store`: the setup of a global store, if there is one
- `styles`: global styles
- `providers` or similar: application-wide wiring, such as error boundaries or analytics

Layouts that wrap every page can live here too. `app` may import from every other layer, and nothing imports from it.

## pages

One slice per page or screen. Very similar pages can share a slice, such as sign-in and sign-up. A page slice usually has:

- `ui`: the page itself, with its loading and error states
- `api`: the data loading and mutations for this page
- `model` or `lib`: only when the page has state or logic of its own

A page can be large. Split it into several files inside the slice before reaching for another layer.

## widgets

Large blocks of UI that work on their own and are reused: a site header, a sidebar, a product list with its filters. Also a good home for page layouts, when routing is nested. A widget composes features, entities and shared UI.

## features

Interactions that bring value to the user and are reused on several pages: "add to cart", "switch language", "leave a comment". Name them after the action. A feature slice may have `ui` for the control, `api` for the request it makes, `model` for its state and validation, and `config`.

Not every interaction is a feature. If one page uses it, it belongs to that page.

## entities

The concepts the business talks about: `user`, `order`, `product`. An entity slice may have:

- `model`: the data shape, its validation and rules, and the stored state
- `api`: the requests for this concept
- `ui`: a reusable way to display it, such as a card or an avatar, without interactions that belong to a feature
- `lib`: calculations on it, such as a price total

Entities sit below features, so an entity never knows which actions exist on it.

## shared

The foundation, with no business knowledge. It has no slices, only segments, and the usual ones are:

- `ui`: the UI kit, such as buttons, inputs and dialogs. Branding such as the logo is fine. Business logic isn't.
- `api`: the API client and, optionally, the request functions and generated backend types
- `lib`: small internal libraries with one focus each, such as dates, colours or text
- `config`: environment variables and global flags
- `routes`: route names or patterns, so that any layer can link to a page
- `i18n`: the translation setup and shared texts

Code usually arrives in `shared` by being extracted from a slice once it proves reusable, not by being planned there.

## Grouping slices

When a layer has many slices, related ones may sit in a folder, such as `entities/payment/invoice` and `entities/payment/receipt`. The group folder holds no code of its own and has no index, and the slices in it still can't import each other. Prefer flat names with a common prefix, such as `pages/encode-base64`, until the layer is hard to scan.
