.. _writing-precisely.practice.715:

------------------------------------------------------------
Term Lattice
------------------------------------------------------------

.. highlights:: Purpose

   This practice defines the term lattice: an implementation
   of the order defined in :ref:`writing-precisely.convention.433`
   that prescribes the sections of each of its document types
   and the semantic load of each section.

Definitions
============================================================

.. glossary::

   Action [pr. 715]
      ~ is the part of a capability, introduced by "I can",
      that names what the solution makes possible.

   Answer [pr. 715]
      ~ is the section of a case study that answers its
      questions, divided into topics and no further.

   Assumptions [pr. 715]
      ~ is the section of a proposition that supports the
      proposition statement through requirements,
      permissions, restrictions and premises.

   Basis [pr. 715]
      ~ is a document whose tier another document reads as
      its catalog of expected terms.

   Capabilities [pr. 715]
      ~ is the section of a proposition that lists what its
      solution makes possible, one capability per element.

   Capability [pr. 715]
      ~ is an element of the capabilities that states one
      thing the solution makes possible through a situation,
      an action and a relief.

   Case Statement [pr. 715]
      ~ is the statement of a case study that consists of an
      optional prerequisite and one or more questions.

   Contributes [pr. 715]
      ~ is the facet, introduced by ``|contributes|``, that
      declares a relation between the term and another term
      of the same system: how the term contributes to it,
      written as "term: by …". See
      :ref:`writing-precisely.perspective.672` for what a
      contribution is.

   Definitions [pr. 715]
      ~ is the section of a convention or a practice that
      lists its entries.

   Dependency [pr. 715]
      ~ is a term that a definition relies on to explain its
      own, identified in the definition by a pointer to the
      term's entry.

   Do [pr. 715]
      ~ is the part of a method, introduced by ``|do|``, that
      lists its steps in order.

   Entry [pr. 715]
      ~ is an element of the definitions that pairs a term
      with its definition, given as facets.

   Facet [pr. 715]
      ~ is a part of an entry, introduced by a guard, that
      states one kind of information about the term. An entry
      holds only the facets that apply to its term, in this
      order: is, contributes, includes, obeys, see also.

   Finding [pr. 715]
      ~ is an element of the findings that gives a verdict on
      one element of the basis and points to the topic of
      the answer that supports it.

   Findings [pr. 715]
      ~ is the section of a case study that lists its
      findings.

   Guard [pr. 715]
      ~ is a marker in the source of a document, written as a
      substitution such as ``|is|``, that introduces a facet
      of an entry or a part of a method. It renders in
      capitals, followed by a colon.

   Impel [pr. 715]
      ~ is the part of a method, introduced by ``|impel|``,
      that lists the procedures the method enables.

   Includes [pr. 715]
      ~ is the facet, introduced by ``|includes|``, that lists
      the defined terms without which the term cannot be
      initialized.

   Is [pr. 715]
      ~ is the facet, introduced by ``|is|``, that names what
      kind of thing the term is in practical terms, not in
      the terms of a strict definition.

   Obeys [pr. 715]
      ~ is the facet, introduced by ``|obeys|``, that lists
      the requirements the term must satisfy, each beginning
      with "must", "must not" or "may".

   Opportunity Statement [pr. 715]
      ~ is a proposition statement that asks whether a
      capability is possible, as a question that the
      solution must answer, and then gives the solution in
      general form. It criticizes nothing: what motivates
      the question stays in the origin.

   Origin [pr. 715]
      ~ is the perspective that a proposition is based on.

   Outlook [pr. 715]
      ~ is the section of a case study that records what the
      case suggests beyond its lattice, without verdicts.

   Permission [pr. 715]
      ~ is an assumption that states what may be done but is
      not required.

   Premise [pr. 715]
      ~ is an assumption that states what is or cannot be,
      whatever anyone does.

   Prerequisite [pr. 715]
      ~ is a general rule or observation that the reader
      needs before the questions of a case statement make
      sense.

   Problem Statement [pr. 715]
      ~ is a proposition statement that names a desired
      outcome, the obstacle that prevents it, and the
      solution in general form.

   Proposition Statement [pr. 715]
      ~ is the statement of a proposition that frames its
      solution: either a problem statement or an opportunity
      statement.

   Purpose [pr. 715]
      ~ is the statement of a convention or a practice that
      names what the document defines.

   Question [pr. 715]
      ~ is an element of a case statement that asks how an
      agent performs the action of a capability. All
      questions of one case statement share its
      prerequisite.

   References [pr. 715]
      ~ is the section of a document that lists its basis,
      its origin and the documents it trusts.

   Reliance [pr. 715]
      ~ is the set of dependencies of one definition.

   Relief [pr. 715]
      ~ is the part of a capability, introduced by "without
      having to", that names the burden the action removes.

   Requirement [pr. 715]
      ~ is an assumption that states what must be done.

   Restriction [pr. 715]
      ~ is an assumption that states what must not be done.

   See Also [pr. 715]
      ~ is the facet, written as a ``seealso`` block, that
      points to the entries of the other terms mentioned in
      the definition.

   Situation [pr. 715]
      ~ is the part of a capability, introduced by "While",
      that names when the action takes place.

   Step [pr. 715]
      ~ is an element of a do part, written as "term:
      action", that names the term the step acts on and the
      action the method performs on it.

   Step Reference [pr. 715]
      ~ is a name that a step gives its result, written as
      "-- as {name}" at the end of the step, so that a later
      step can use the result as {name}.

   Term Lattice [pr. 715]
      ~ is an implementation of an order that prescribes the
      sections of each of its document types and the semantic
      load of each section.

   Topic [pr. 715]
      ~ is a part of the answer that serves at least one
      question of the case statement.

   Trust [pr. 715]
      ~ is a document whose definitions another document
      accepts for the terms it uses, without reading its tier
      as a catalog.

   Verdict [pr. 715]
   
      ~ is the result of applying one element of the basis
      to the case: it holds, it fails, it leaves a gap, or it
      remains open.

      .. note::

         A gap means the basis lacks a term or rule the case
         needs. Open means the case raises a question the
         basis cannot settle either way.


Methods
============================================================

The methods describe how to compose each document type of
the term lattice so that its sections carry what this
practice prescribes. The subsections follow the order of
:ref:`writing-precisely.convention.433`: proposition, convention,
practice and case study, followed by methods that apply to
every document type. Within a subsection, the methods follow
the sections of the document type.

This arrangement is the order of reading, not the order of
work. An agent may start with any document type, provided
that every document reads its basis. Where a method
implements a capability of
:ref:`writing-precisely.proposition.169`, the method names
it.

Composing a Proposition
------------------------------------------------------------

.. rubric:: Naming the origin

A proposition is based on one perspective, its origin. The
perspective is not a document type of the order and has no
tier, but it is part of the system: a proposition cannot be
based on an idea that no perspective has captured.

1. List the perspective under Origin in the references.
2. Do not copy the text of the perspective into the
   proposition.

.. rubric:: Writing the proposition statement

1. Choose a problem statement if something desired cannot
   happen because of an obstacle. Choose an opportunity
   statement if something may become possible that was not
   possible before.
2. For a problem statement, name the desired outcome, then
   the obstacle that prevents it. For an opportunity
   statement, ask whether the capability is possible, and
   leave what motivates the question to the origin.
3. Close with the solution in general form. The solution is
   what makes the proposition unique.

.. rubric:: Introducing foundation terms

Implements capability 1.

1. Treat every term of the proposition that is neither
   general language nor declared in a trusted tier as a
   foundation term.
2. Declare each foundation term in the proposition statement
   or in a capability, using only expected terms.

.. rubric:: Writing capabilities

1. Write one capability for each part of the solution that
   the proposition statement names.
2. Begin the situation with "While", the action with "I
   can", and the relief with "without having to".
3. Name in the relief a burden that the action removes, not
   a benefit it adds.
4. Keep all capabilities on one level: none may be a part of
   another.

.. rubric:: Writing assumptions

1. Write each assumption as exactly one of a requirement
   ("must"), a permission ("may"), a restriction ("must
   not") or a premise ("is" or "cannot").
2. Split an assumption that combines two of them.
3. Use assumptions for limits that hold across all
   capabilities. A limit that concerns one capability
   belongs in its relief.

.. rubric:: Verifying a proposition

1. It has exactly one proposition statement.
2. Each capability has a situation, an action and a relief.
3. Each assumption is exactly one of a requirement, a
   permission, a restriction or a premise.
4. Its references list one origin, may list trust, and list
   no basis.

Composing a Convention
------------------------------------------------------------

.. rubric:: Reading the proposition

Implements capability 3.

1. List the proposition under Basis in the references. A
   convention has exactly one.
2. Use the terms of the proposition's tier without declaring
   them again.

.. rubric:: Writing the purpose

1. Name what the convention declares, in one or two
   sentences.

.. rubric:: Writing entries

Implements capability 2.

1. Write an entry for a term needed to understand what the
   system is. A term needed only to write or check a
   document belongs in a practice.
2. Let each entry answer the question "what is it?"
3. Write a new entry only if its reliance lies within the
   convention's own entries, the tier of the proposition,
   trusted tiers and general language. Otherwise, report the
   missing term as a gap in the proposition.

.. rubric:: Verifying a convention

1. It has a purpose and definitions.
2. Its basis is exactly one proposition.
3. Each dependency points to an entry in its own
   definitions, in the tier of its basis, or in a trusted
   tier.
4. Each capability of its basis is served by at least one
   of its definitions or methods.

Composing a Practice
------------------------------------------------------------

.. rubric:: Reading the conventions

Implements capability 3.

1. List one or more conventions under Basis in the
   references. The proposition that they implement may be
   listed under Basis, too.
2. Use the terms of their tiers without declaring them
   again.
3. If two conventions of the basis declare the same term
   differently, state in an entry which declaration the
   practice follows.

.. rubric:: Writing the purpose

1. Name what the practice declares, in one or two sentences.

.. rubric:: Writing entries

Implements capability 2.

1. Write an entry for a term needed to write or check a
   document.
2. Let each entry answer the question "what does it consist
   of, and what goes where?"
3. Write a new entry only if its reliance lies within the
   practice's own entries, the tiers of its basis, trusted
   tiers and general language. Otherwise, report the missing
   term as a gap in the basis.

.. rubric:: Writing methods

1. Name each method by the action it describes, and by the
   term it acts on where there is one.
2. Arrange the methods in an order that the reader can
   follow. If the arrangement is not evident, explain it in
   a preamble.
3. Name the capability a method implements, where naming it
   helps the reader.

.. rubric:: Verifying a practice

1. It has a purpose, definitions and methods.
2. Its basis is one or more conventions, and possibly the
   proposition that they implement.
3. Each dependency points to an entry in its own
   definitions, in a tier of its basis, or in a trusted
   tier.

Composing a Case Study
------------------------------------------------------------

.. rubric:: Asking the questions

1. If the questions need a general rule or observation to
   make sense, state it first as the prerequisite.
2. Ask how an agent performs the action of a capability.
3. Ask several questions only if they share the
   prerequisite. Otherwise, write separate case studies.

.. rubric:: Writing the answer

1. Divide the answer into topics, and the topics no further.
2. Let each topic serve at least one question, and serve
   every question by at least one topic.
3. Use only terms from the tiers of the basis, terms the case
   statement declares, and general language.

.. rubric:: Recording findings

1. For each element of the basis that the answer touches,
   record a finding with its verdict and a pointer to the
   topic that supports it.
2. Choose "fails" if the element gives a wrong or
   contradictory result, "gap" if the basis lacks what the
   case needs, and "open" if the case raises a question the
   basis cannot settle.
3. Do not supply what a gap reveals. It belongs to the
   document that lacks it.

.. rubric:: Writing the outlook

1. Record what the case suggests beyond its lattice, without
   verdicts.
2. Leave out the outlook if the case suggests nothing beyond
   its lattice.

.. rubric:: Verifying a case study

1. Its case statement has one or more questions, each asking
   how an agent performs the action of a capability, and at
   most one prerequisite they share.
2. Each topic of the answer serves at least one question,
   and each question is served by at least one topic.
3. Each finding gives a verdict on one element of the basis
   and points to the topic that supports it.
4. All documents of its basis are connected through bases.

Methods for Every Document Type
------------------------------------------------------------

.. rubric:: Writing facets

In a convention or a practice:

1. Give each entry only the facets that apply to its term,
   in the order is, contributes, includes, obeys.
2. Write each requirement of an obeys facet as one element
   that begins with "must", "must not" or "may".
3. Close the entry with a see also facet.

.. rubric:: Writing the steps of a method

In a convention or a practice:

1. List the steps under a do part, in order. A convention
   may number its steps instead.
2. Write each step as "term: action".
3. Where a later step uses the result of a step, end that
   step with "-- as {name}", and use {name} in the later
   step.
4. List under an impel part the procedures that the method
   enables, if any.

.. rubric:: Pointing to dependencies

1. In each definition, point to the entry of every term the
   definition relies on, in its see also facet.
2. Let the pointer carry the suffix of its entry: "[conv.
   NNN]" for a convention, "[pr. NNN]" for a practice.

.. note::

   Documents written before this revision, such as
   :ref:`writing-precisely.convention.274`, carry the suffix
   in parentheses: "(conv. NNN)". A reader reads both forms
   alike.

.. rubric:: Verifying terms

Implements capability 4.

1. Verify a document against its own type, reading no
   documents other than those listed in its references.
2. Check that each term the document uses is declared in its
   own entries or in a tier of its basis or trust, or is
   general language. In a proposition, foundation terms are
   allowed, too.
3. Treat any other term as an error.

.. rubric:: Reading the level of detail of a term

Implements capability 5.

1. Read the suffix of the term's entry: "[conv. NNN]" names
   a convention, "[pr. NNN]" a practice.
2. The level of detail of the term is the position of that
   document type in the order.
3. A term without a suffix is either general language or a
   foundation term of the proposition, which is the most
   general level.
4. Because a pointer carries the suffix of its entry, the
   level of every dependency can be read without opening the
   document that declares it.


|h.ref|
============================================================

Basis
   - :ref:`writing-precisely.convention.433`

Trust
   - :ref:`writing-precisely.convention.274`

|h.page-info|
============================================================

.. include:: tables/page-info.practice.715.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
