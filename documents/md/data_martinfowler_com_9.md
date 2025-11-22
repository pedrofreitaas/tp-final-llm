## Topics

[Architecture](/architecture)

[Refactoring](https://refactoring.com/)

[Agile](/agile.html)

[Delivery](/delivery.html)

[Microservices](/microservices)

[Data](/data)

[Testing](/testing)

[DSL](/dsl.html)

## about me

[About](/aboutMe.html)

[Books](/books)

[FAQ](/faq.html)

## content

[Videos](/videos.html)

[Content Index](/tags)

[Board Games](/articles/eurogames)

[Photography](/photos)

## Thoughtworks

[Home](https://thoughtworks.com/)

[Insights](https://thoughtworks.com/insights)

[Careers](https://thoughtworks.com/careers)

[Radar](https://thoughtworks.com/radar)

[Engineering](https://www.thoughtworks.com/engineering)

## follow

[RSS](/feed.atom)

[Mastodon](https://toot.thoughtworks.com/@mfowler)

[LinkedIn](https://www.linkedin.com/in/martin-fowler-com/)

[Bluesky](https://bsky.app/profile/martinfowler.com)

[X](https://www.twitter.com/martinfowler)

[BGG](https://boardgamegeek.com/blog/13064/martins-7th-decade)

# Repository

Mediates between the domain and data mapping layers using a

collection-like interface for accessing domain objects.

<!-- image -->

A system with a complex domain model often benefits from a

layer, such as the one provided by

[Data Mapper](dataMapper.html) , that isolates

domain objects from details of the database access code. In such

systems it can be worthwhile to build another layer of abstraction

over the mapping layer where query construction code is concentrated.

This becomes more important when there are a large number of domain

classes or heavy querying. In these cases particularly, adding this

layer helps minimize duplicate query logic.

A Repository mediates between the domain and data mapping

layers, acting like an in-memory domain object collection. Client

objects construct query specifications declaratively and submit them

to Repository for satisfaction. Objects can be added to and removed

from the Repository, as they can from a simple collection of objects,

and the mapping code encapsulated by the Repository will carry out the

appropriate operations behind the scenes. Conceptually, a Repository

encapsulates the set of objects persisted in a data store and the

operations performed over them, providing a more object-oriented view

of the persistence layer. Repository also supports the objective of

achieving a clean separation and one-way dependency between the domain

and data mapping layers.

## Note

You can also find a good write-up of this pattern in [Domain](https://www.amazon.com/gp/product/0321125215/ref=as_li_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=0321125215&linkCode=as2&tag=martinfowlerc-20)

[Driven Design](https://www.amazon.com/gp/product/0321125215/ref=as_li_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=0321125215&linkCode=as2&tag=martinfowlerc-20)

.

for more details go to [Chapter 13](https://learning.oreilly.com/library/view/patterns-of-enterprise/0321127420/ch13.html#ch13lev1sec3) of the online ebook at oreilly.com

<!-- image -->

This pattern is part of [Patterns of Enterprise Application Architecture](.)

Edward Hieatt and Rob Mee

05 March 2003

## Topics

[Architecture](/architecture)

[Refactoring](https://refactoring.com/)

[Agile](/agile.html)

[Delivery](/delivery.html)

[Microservices](/microservices)

[Data](/data)

[Testing](/testing)

[DSL](/dsl.html)

## about me

[About](/aboutMe.html)

[Books](/books)

[FAQ](/faq.html)

## content

[Videos](/videos.html)

[Content Index](/tags)

[Board Games](/articles/eurogames)

[Photography](/photos)

## Thoughtworks

[Home](https://thoughtworks.com/)

[Insights](https://thoughtworks.com/insights)

[Careers](https://thoughtworks.com/careers)

[Radar](https://thoughtworks.com/radar)

[Engineering](https://www.thoughtworks.com/engineering)

## follow

[RSS](/feed.atom)

[Mastodon](https://toot.thoughtworks.com/@mfowler)

[LinkedIn](https://www.linkedin.com/in/martin-fowler-com/)

[Bluesky](https://bsky.app/profile/martinfowler.com)

[X](https://www.twitter.com/martinfowler)

[BGG](https://boardgamegeek.com/blog/13064/martins-7th-decade)