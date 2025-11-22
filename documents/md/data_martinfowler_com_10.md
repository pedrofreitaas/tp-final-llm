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

# Gateway

An object that encapsulates access to an external system or

resource.

<!-- image -->

Interesting software rarely lives in isolation. Even the purest

object-oriented system often has to deal with things that aren't

objects, such as relational data-base tables, CICS transactions, and

XML data structures.

When accessing external resources like this, you'll usually get

APIs for them. However, these APIs are naturally going to be somewhat

complicated because they take the nature of the resource into account.

Anyone who needs to under-stand a resource needs to understand its API

- whether JDBC and SQL for rela-tional databases or W3C or JDOM for

XML. Not only does this make the software harder to understand, it

also makes it much harder to change should you shift some data from a

relational database to an XML message at some point in the future.

The answer is so common that it's hardly worth stating. Wrap

all the special API code into a class whose interface looks like a

regular object. Other objects access the resource through this

Gateway, which translates the simple method calls into the appropriate

specialized API.

## Note

In 2021 I published a [**more**](/articles/gateway-pattern.html)

[**detailed explanation of the Gateway pattern**](/articles/gateway-pattern.html)

, which is better than the

one in the book.

for more details go to [Chapter 18](https://learning.oreilly.com/library/view/patterns-of-enterprise/0321127420/ch18.html#ch18lev1sec1) of the online ebook at oreilly.com

<!-- image -->

This pattern is part of [Patterns of Enterprise Application Architecture](.)

[Martin Fowler](/)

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