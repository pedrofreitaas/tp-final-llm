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

# Service Layer

Defines an application's boundary with a layer of services that

establishes a set of available operations and coordinates the

application's response in each operation.

<!-- image -->

Enterprise applications typically require different kinds of

interfaces to the data they store and the logic they implement: data

loaders, user interfaces, integration gateways, and others. Despite

their different purposes, these interfaces often need common

interactions with the application to access and manipulate its data

and invoke its business logic. The interactions may be complex,

involv-ing transactions across multiple resources and the coordination

of several responses to an action. Encoding the logic of the

interactions separately in each interface causes a lot of

duplication.

A Service Layer defines an application's boundary

and its set of available operations from the perspective of

interfacing client layers. It encapsulates the application's business

logic, controlling transactions and coor-dinating responses in the

implementation of its operations.

for more details go to [Chapter 09](https://learning.oreilly.com/library/view/patterns-of-enterprise/0321127420/ch09.html#ch09lev1sec4) of the online ebook at oreilly.com

<!-- image -->

This pattern is part of [Patterns of Enterprise Application Architecture](.)

Randy Stafford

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