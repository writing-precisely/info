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
   :sorted:

   Action [pr. 715]

      |is| a part of a capability, introduced by "I can"

      |contributes| capability: by naming what the solution
      makes possible

      .. seealso::

         - :term:`Capability [pr. 715]`


   Answer [pr. 715]

      |is| a section of a case study

      |contributes| case statement: by answering its
      questions

      |includes| topics

      |obeys| must be divided into topics, and the topics no
      further

      .. seealso::

         - :term:`Case Statement [pr. 715]`
         - :term:`Case Study [conv. 433]`
         - :term:`Question [pr. 715]`
         - :term:`Topic [pr. 715]`


   Assumptions [pr. 715]

      |is| a section of a proposition

      |contributes| proposition statement: by supporting it
      through requirements, permissions, restrictions and
      premises

      .. seealso::

         - :term:`Permission [pr. 715]`
         - :term:`Premise [pr. 715]`
         - :term:`Proposition [conv. 433]`
         - :term:`Proposition Statement [pr. 715]`
         - :term:`Requirement [pr. 715]`
         - :term:`Restriction [pr. 715]`


   Basis [pr. 715]

      |is| a document whose tier another document reads as
      its catalogue of expected terms

      |obeys| must be listed under Basis in the references
      of the document that reads it

      .. seealso::

         - :term:`Document [conv. 433]`
         - :term:`Expected Term [conv. 274]`
         - :term:`References [pr. 715]`
         - :term:`Tier [conv. 433]`


   Capabilities [pr. 715]

      |is| a section of a proposition

      |contributes| proposition statement: by listing what
      its solution makes possible

      |includes| capabilities

      |obeys| must hold one capability per element

      .. seealso::

         - :term:`Capability [pr. 715]`
         - :term:`Proposition [conv. 433]`
         - :term:`Proposition Statement [pr. 715]`


   Capability [pr. 715]

      |is| an element of the capabilities

      |contributes| capabilities: by stating one thing the
      solution makes possible

      |includes|

         - situation
         - action
         - relief

      .. seealso::

         - :term:`Action [pr. 715]`
         - :term:`Capabilities [pr. 715]`
         - :term:`Relief [pr. 715]`
         - :term:`Situation [pr. 715]`


   Case Statement [pr. 715]

      |is| the statement of a case study

      |includes| questions

      |obeys|

         - must hold one or more questions
         - may begin with a prerequisite

      .. seealso::

         - :term:`Case Study [conv. 433]`
         - :term:`Prerequisite [pr. 715]`
         - :term:`Question [pr. 715]`


   Contributes [pr. 715]

      |is| a facet, introduced by ``|contributes|``

      |contributes| entry: by declaring how the term
      contributes to another term of the same system,
      written as "term: by …"

      See :ref:`writing-precisely.perspective.672` for what a
      contribution is.

      .. seealso::

         - :term:`Entry [pr. 715]`
         - :term:`Facet [pr. 715]`
         - :term:`Guard [pr. 715]`


   Definitions [pr. 715]

      |is| a section of a convention or a practice

      |includes| entries

      .. seealso::

         - :term:`Convention [conv. 433]`
         - :term:`Entry [pr. 715]`
         - :term:`Practice [conv. 433]`


   Dependency [pr. 715]

      |is| a term that a definition relies on to explain its
      own

      |obeys| must be identified in the definition by a
      pointer to the term's entry

      .. seealso::

         - :term:`Entry [pr. 715]`
         - :term:`Reliance [pr. 715]`
         - :term:`See Also [pr. 715]`
         - :term:`Term [conv. 274]`


   Do [pr. 715]

      |is| a part of a method, introduced by ``|do|``

      |includes| steps

      |obeys| must list its steps in order

      .. seealso::

         - :term:`Guard [pr. 715]`
         - :term:`Method [pr. 715]`
         - :term:`Step [pr. 715]`


   Entry [pr. 715]

      |is| an element of the definitions

      |contributes| definitions: by pairing a term with its
      definition, given as facets

      |includes|

         - term
         - facets

      |obeys| may carry, before its see also facet, notes in
      ``important`` blocks and examples in ``admonition``
      blocks

      .. seealso::

         - :term:`Definitions [pr. 715]`
         - :term:`Facet [pr. 715]`
         - :term:`See Also [pr. 715]`
         - :term:`Term [conv. 274]`


   Example [pr. 715]

      |is| an element of the examples

      |contributes| practice: by showing its terms at work in
      one complete instance

      |obeys|

         - must be introduced by a rubric that names what it
           shows
         - must give the instance first, then explain it in
           the terms of the practice and its basis

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Examples [pr. 715]`
         - :term:`Practice [conv. 433]`


   Examples [pr. 715]

      |is| a section of a practice, between its definitions
      and its methods

      |includes| examples

      |obeys| may be left out

      .. seealso::

         - :term:`Definitions [pr. 715]`
         - :term:`Example [pr. 715]`
         - :term:`Methods [pr. 715]`
         - :term:`Practice [conv. 433]`


   Facet [pr. 715]

      |is| a part of an entry, introduced by a guard

      |contributes| entry: by stating one kind of information
      about the term

      |obeys|

         - must appear only where it applies to the term
         - must follow the order is, contributes, includes,
           obeys, see also

      .. seealso::

         - :term:`Contributes [pr. 715]`
         - :term:`Entry [pr. 715]`
         - :term:`Guard [pr. 715]`
         - :term:`Includes [pr. 715]`
         - :term:`Is [pr. 715]`
         - :term:`Obeys [pr. 715]`
         - :term:`See Also [pr. 715]`


   Finding [pr. 715]

      |is| an element of the findings

      |contributes| case study: by giving a verdict on one
      element of the basis

      |obeys| must point to the topic of the answer that
      supports it

      .. seealso::

         - :term:`Answer [pr. 715]`
         - :term:`Basis [pr. 715]`
         - :term:`Findings [pr. 715]`
         - :term:`Topic [pr. 715]`
         - :term:`Verdict [pr. 715]`


   Findings [pr. 715]

      |is| a section of a case study

      |includes| findings

      .. seealso::

         - :term:`Case Study [conv. 433]`
         - :term:`Finding [pr. 715]`


   Guard [pr. 715]

      |is| a marker in the source of a document, written as
      a substitution such as ``|is|``

      |contributes|

         - entry: by introducing one of its facets
         - method: by introducing one of its parts

      |obeys| must render in capitals, followed by a colon

      .. seealso::

         - :term:`Do [pr. 715]`
         - :term:`Entry [pr. 715]`
         - :term:`Facet [pr. 715]`
         - :term:`Impel [pr. 715]`
         - :term:`Method [pr. 715]`


   Impel [pr. 715]

      |is| a part of a method, introduced by ``|impel|``

      |contributes| method: by listing the procedures it
      enables

      |obeys| may be left out when the method enables no
      procedure

      .. seealso::

         - :term:`Do [pr. 715]`
         - :term:`Guard [pr. 715]`
         - :term:`Method [pr. 715]`


   Includes [pr. 715]

      |is| a facet, introduced by ``|includes|``

      |contributes| entry: by listing the defined terms
      without which the term cannot be initialised

      .. seealso::

         - :term:`Entry [pr. 715]`
         - :term:`Facet [pr. 715]`
         - :term:`Guard [pr. 715]`


   Is [pr. 715]

      |is| a facet, introduced by ``|is|``

      |contributes| entry: by naming what kind of thing the
      term is in practical terms, not in the terms of a
      strict definition

      .. seealso::

         - :term:`Entry [pr. 715]`
         - :term:`Facet [pr. 715]`
         - :term:`Guard [pr. 715]`


   Method [pr. 715]

      |is| an element of the methods

      |contributes| document: by naming an action on a term
      and stating how it is performed

      |includes| do

      |obeys|

         - must be named "Term: Action", after the term it
           acts on and the action it describes
         - may carry an impel part after its do part

      .. seealso::

         - :term:`Do [pr. 715]`
         - :term:`Impel [pr. 715]`
         - :term:`Methods [pr. 715]`
         - :term:`Term [conv. 274]`


   Methods [pr. 715]

      |is| a section of a convention or a practice

      |includes| methods

      |obeys| must be present in a practice, and may be left
      out of a convention

      .. seealso::

         - :term:`Convention [conv. 433]`
         - :term:`Method [pr. 715]`
         - :term:`Practice [conv. 433]`


   Notation [pr. 715]

      |is| a document whose notation another document uses to
      write spellings, without reading its tier as a catalogue

      |obeys| must be listed under Notation in the references
      of the document that uses it

      .. seealso::

         - :term:`Document [conv. 433]`
         - :term:`References [pr. 715]`
         - :term:`Tier [conv. 433]`
         - :term:`Used By [pr. 715]`


   Obeys [pr. 715]

      |is| a facet, introduced by ``|obeys|``

      |contributes| entry: by listing the rules the term must
      satisfy

      |obeys| must begin each rule with "must", "must not" or
      "may"

      .. seealso::

         - :term:`Entry [pr. 715]`
         - :term:`Facet [pr. 715]`
         - :term:`Guard [pr. 715]`


   Opportunity Statement [pr. 715]

      |is| a proposition statement

      |contributes| proposition: by asking whether a
      capability is possible, as a question that the solution
      must answer, and then giving the solution in general
      form

      |obeys| must criticise nothing: what motivates the
      question stays in the origin

      .. seealso::

         - :term:`Capability [pr. 715]`
         - :term:`Origin [pr. 715]`
         - :term:`Proposition [conv. 433]`
         - :term:`Proposition Statement [pr. 715]`


   Origin [pr. 715]

      |is| the perspective that a proposition is based on

      |obeys|

         - must be listed in the references of the
           proposition as a link without a rubric, ahead of
           any rubric
         - must not be copied into the proposition

      .. important::

         A perspective is not a document type of the order
         and has no tier, but it is part of the system: a
         proposition cannot be based on an idea that no
         perspective has captured.

      .. seealso::

         - :term:`Order [conv. 433]`
         - :term:`Proposition [conv. 433]`
         - :term:`References [pr. 715]`
         - :term:`Tier [conv. 433]`


   Outlook [pr. 715]

      |is| a section of a case study

      |contributes| case study: by recording what the case
      suggests beyond its lattice

      |obeys|

         - must hold no verdicts
         - may be left out when the case suggests nothing
           beyond its lattice

      .. seealso::

         - :term:`Case Study [conv. 433]`
         - :term:`Verdict [pr. 715]`


   Permission [pr. 715]

      |is| an assumption

      |contributes| proposition statement: by stating what
      may be done but is not required

      |obeys| must be written with "may"

      .. seealso::

         - :term:`Assumptions [pr. 715]`


   Premise [pr. 715]

      |is| an assumption

      |contributes| proposition statement: by stating what
      is or cannot be, whatever anyone does

      |obeys| must be written with "is" or "cannot"

      .. seealso::

         - :term:`Assumptions [pr. 715]`


   Prerequisite [pr. 715]

      |is| a general rule or observation

      |contributes| case statement: by giving the reader what
      its questions need to make sense

      |obeys| must be shared by all questions of its case
      statement

      .. seealso::

         - :term:`Case Statement [pr. 715]`
         - :term:`Question [pr. 715]`


   Problem Statement [pr. 715]

      |is| a proposition statement

      |contributes| proposition: by naming a desired outcome,
      the obstacle that prevents it, and the solution in
      general form

      .. seealso::

         - :term:`Proposition [conv. 433]`
         - :term:`Proposition Statement [pr. 715]`


   Proposition Statement [pr. 715]

      |is| the statement of a proposition, one of the
      following:

         - problem statement
         - opportunity statement

      |contributes| proposition: by framing its solution

      |obeys| must be exactly one in each proposition

      .. seealso::

         - :term:`Opportunity Statement [pr. 715]`
         - :term:`Problem Statement [pr. 715]`
         - :term:`Proposition [conv. 433]`


   Purpose [pr. 715]

      |is| the statement of a convention or a practice

      |contributes| document: by naming what it defines

      .. seealso::

         - :term:`Convention [conv. 433]`
         - :term:`Practice [conv. 433]`


   Question [pr. 715]

      |is| an element of a case statement

      |contributes| case study: by asking how an agent
      performs the action of a capability

      |obeys| must share the prerequisite of its case
      statement with all other questions of it

      .. seealso::

         - :term:`Action [pr. 715]`
         - :term:`Capability [pr. 715]`
         - :term:`Case Statement [pr. 715]`
         - :term:`Prerequisite [pr. 715]`


   References [pr. 715]

      |is| a section of a document

      |contributes| document: by listing the documents it
      relates to

      |obeys|

         - must list the origin of a proposition as a link
           without a rubric
         - must list every other document under the rubric
           of its kind, in the order Basis, Trust, Notation,
           Used by
         - may leave out a rubric that lists no document

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Notation [pr. 715]`
         - :term:`Origin [pr. 715]`
         - :term:`Trust [pr. 715]`
         - :term:`Used By [pr. 715]`


   Reliance [pr. 715]

      |is| the set of dependencies of one definition

      .. seealso::

         - :term:`Dependency [pr. 715]`


   Relief [pr. 715]

      |is| a part of a capability, introduced by "without
      having to"

      |contributes| capability: by naming the burden the
      action removes

      |obeys| must name a burden that the action removes, not
      a benefit it adds

      .. seealso::

         - :term:`Action [pr. 715]`
         - :term:`Capability [pr. 715]`


   Requirement [pr. 715]

      |is| an assumption

      |contributes| proposition statement: by stating what
      must be done

      |obeys| must be written with "must"

      .. seealso::

         - :term:`Assumptions [pr. 715]`


   Restriction [pr. 715]

      |is| an assumption

      |contributes| proposition statement: by stating what
      must not be done

      |obeys| must be written with "must not"

      .. seealso::

         - :term:`Assumptions [pr. 715]`


   See Also [pr. 715]

      |is| a facet, written as a ``seealso`` block

      |contributes| entry: by pointing to the entries of the
      other terms mentioned in the definition

      |obeys| must close the entry

      .. seealso::

         - :term:`Dependency [pr. 715]`
         - :term:`Entry [pr. 715]`
         - :term:`Facet [pr. 715]`


   Situation [pr. 715]

      |is| a part of a capability, introduced by "While"

      |contributes| capability: by naming when the action
      takes place

      .. seealso::

         - :term:`Action [pr. 715]`
         - :term:`Capability [pr. 715]`


   Step [pr. 715]

      |is| an element of a do part, written as "term:
      action"

      |contributes| method: by naming the term the step acts
      on and the action the method performs on it

      .. seealso::

         - :term:`Do [pr. 715]`
         - :term:`Method [pr. 715]`
         - :term:`Step Reference [pr. 715]`


   Step Reference [pr. 715]

      |is| a name that a step gives its result, written as
      "-- as {name}" at the end of the step

      |contributes| step: by letting a later step use the
      result as {name}

      .. seealso::

         - :term:`Step [pr. 715]`


   Term Lattice [pr. 715]

      |is| an implementation of an order

      |contributes| order: by prescribing the sections of
      each of its document types and the semantic load of
      each section

      .. seealso::

         - :term:`Document Type [conv. 433]`
         - :term:`Order [conv. 433]`


   Topic [pr. 715]

      |is| a part of the answer

      |obeys| must serve at least one question of the case
      statement

      .. seealso::

         - :term:`Answer [pr. 715]`
         - :term:`Case Statement [pr. 715]`
         - :term:`Question [pr. 715]`


   Trust [pr. 715]

      |is| a document whose definitions another document
      accepts for the terms it uses, without reading its tier
      as a catalogue

      |obeys| must be listed under Trust in the references of
      the document that accepts it

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`References [pr. 715]`
         - :term:`Tier [conv. 433]`


   Used By [pr. 715]

      |is| a document that relies on another document without
      reading it as its basis

      |obeys| may be listed under Used by in the references
      of the document it relies on

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Notation [pr. 715]`
         - :term:`References [pr. 715]`


   Verdict [pr. 715]

      |is| the result of applying one element of the basis to
      the case, one of the following:

         - holds
         - fails
         - gap
         - open

      .. important::

         A gap means the basis lacks a term or rule the case
         needs. Open means the case raises a question the
         basis cannot settle either way.

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Finding [pr. 715]`


Methods
============================================================

The methods describe how to compose each document type of
the term lattice so that its sections carry what this
practice prescribes. The subsections follow the order of
:ref:`writing-precisely.convention.433`: proposition, convention,
practice and case study, followed by methods that apply to
more than one document type. Within a subsection, the methods
follow the sections of the document type.

This arrangement is the order of reading, not the order of
work. An agent may start with any document type, provided
that every document reads its basis. Where a method
implements a capability of
:ref:`writing-precisely.proposition.169`, the method names
it.

Composing a Proposition
------------------------------------------------------------

.. glossary::

   Origin: Name [pr. 715]

      |do|

         - origin: list in the references as a link without
           a rubric
         - perspective: leave its text out of the proposition

      .. seealso::

         - :term:`Origin [pr. 715]`
         - :term:`References [pr. 715]`


   Proposition Statement: Write [pr. 715]

      |do|

         - proposition statement: choose a problem statement
           if something desired cannot happen because of an
           obstacle, or an opportunity statement if something
           may become possible that was not possible before
           -- as {statement}
         - {statement}: for a problem statement, name the
           desired outcome, then the obstacle that prevents
           it; for an opportunity statement, ask whether the
           capability is possible, and leave what motivates
           the question to the origin
         - solution: close {statement} with it, in general
           form

      .. important::

         The solution is what makes the proposition unique.

      .. seealso::

         - :term:`Opportunity Statement [pr. 715]`
         - :term:`Origin [pr. 715]`
         - :term:`Problem Statement [pr. 715]`
         - :term:`Proposition Statement [pr. 715]`


   Foundation Term: Introduce [pr. 715]

      Implements capability 1.

      |do|

         - terms of the proposition: treat each that is
           neither general language nor declared in a trusted
           tier as a foundation term -- as {foundation terms}
         - {foundation terms}: declare each in the proposition
           statement or in a capability, using only expected
           terms

      .. seealso::

         - :term:`Capability [pr. 715]`
         - :term:`Expected Term [conv. 274]`
         - :term:`Foundation Term [conv. 433]`
         - :term:`Proposition Statement [pr. 715]`
         - :term:`Trust [pr. 715]`


   Capabilities: Write [pr. 715]

      |do|

         - capabilities: write one for each part of the
           solution that the proposition statement names
         - capability: begin the situation with "While", the
           action with "I can", and the relief with "without
           having to"
         - relief: name a burden that the action removes, not
           a benefit it adds
         - capabilities: keep on one level, so that none is a
           part of another

      .. seealso::

         - :term:`Action [pr. 715]`
         - :term:`Capabilities [pr. 715]`
         - :term:`Capability [pr. 715]`
         - :term:`Relief [pr. 715]`
         - :term:`Situation [pr. 715]`


   Assumptions: Write [pr. 715]

      |do|

         - assumption: write each as exactly one of a
           requirement ("must"), a permission ("may"), a
           restriction ("must not") or a premise ("is" or
           "cannot")
         - assumption: split each that combines two of them
         - limits: keep under assumptions those that hold
           across all capabilities, and move a limit that
           concerns one capability into its relief

      .. seealso::

         - :term:`Assumptions [pr. 715]`
         - :term:`Permission [pr. 715]`
         - :term:`Premise [pr. 715]`
         - :term:`Relief [pr. 715]`
         - :term:`Requirement [pr. 715]`
         - :term:`Restriction [pr. 715]`


   Proposition: Verify [pr. 715]

      |do|

         - proposition statement: check that there is exactly
           one
         - capabilities: check that each has a situation, an
           action and a relief
         - assumptions: check that each is exactly one of a
           requirement, a permission, a restriction or a
           premise
         - references: check that they list one origin, may
           list trust, and list no basis

      .. seealso::

         - :term:`Assumptions [pr. 715]`
         - :term:`Capabilities [pr. 715]`
         - :term:`Proposition Statement [pr. 715]`
         - :term:`References [pr. 715]`


Composing a Convention
------------------------------------------------------------

.. glossary::

   Proposition: Read [pr. 715]

      Implements capability 3.

      |do|

         - proposition: list under Basis in the references;
           a convention has exactly one
         - terms of the proposition's tier: use without
           declaring them again

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Proposition [conv. 433]`
         - :term:`Tier [conv. 433]`


   Convention: Verify [pr. 715]

      |do|

         - convention: check that it has a purpose and
           definitions
         - basis: check that it is exactly one proposition
         - dependencies: check that each points to an entry in
           the convention's own definitions, in the tier of its
           basis, or in a trusted tier
         - capabilities of the basis: check that each is
           served by at least one definition or method of the
           convention

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Capability [pr. 715]`
         - :term:`Convention [conv. 433]`
         - :term:`Dependency [pr. 715]`
         - :term:`Term: Verify [pr. 715]`


Composing a Practice
------------------------------------------------------------

.. glossary::

   Conventions: Read [pr. 715]

      Implements capability 3.

      |do|

         - conventions: list one or more under Basis in the
           references, and the proposition that they
           implement, too, where the practice reads it
         - terms of their tiers: use without declaring them
           again
         - term that two conventions of the basis declare
           differently: state in an entry which declaration
           the practice follows

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Convention [conv. 433]`
         - :term:`Entry [pr. 715]`
         - :term:`Tier [conv. 433]`


   Examples: Write [pr. 715]

      |do|

         - instance: choose one that shows the terms of the
           practice at work -- as {instance}
         - example: introduce with a rubric that names what
           {instance} shows
         - {instance}: give as a literal block or a table
         - {instance}: explain in the terms of the practice and
           its basis

      .. seealso::

         - :term:`Example [pr. 715]`
         - :term:`Examples [pr. 715]`


   Method: Write [pr. 715]

      |do|

         - method: name by the term it acts on and the action
           it describes, as "Term: Action"
         - methods: arrange in an order that the reader can
           follow, and explain the arrangement in a preamble
           if it is not evident
         - capability: name the one that a method implements,
           where naming it helps the reader

      |impel|

         - step: write

      .. seealso::

         - :term:`Method [pr. 715]`
         - :term:`Methods [pr. 715]`
         - :term:`Step: Write [pr. 715]`


   Practice: Verify [pr. 715]

      |do|

         - practice: check that it has a purpose, definitions
           and methods
         - basis: check that it is one or more conventions,
           and possibly the proposition that they implement
         - dependencies: check that each points to an entry in
           the practice's own definitions, in a tier of its
           basis, or in a trusted tier

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Dependency [pr. 715]`
         - :term:`Practice [conv. 433]`
         - :term:`Term: Verify [pr. 715]`


Composing a Case Study
------------------------------------------------------------

.. glossary::

   Case Statement: Write [pr. 715]

      |do|

         - prerequisite: state first, if the questions need a
           general rule or observation to make sense
         - question: ask how an agent performs the action of
           a capability
         - questions: ask several only if they share the
           prerequisite, and write separate case studies
           otherwise

      .. seealso::

         - :term:`Case Statement [pr. 715]`
         - :term:`Prerequisite [pr. 715]`
         - :term:`Question [pr. 715]`


   Answer: Write [pr. 715]

      |do|

         - answer: divide into topics, and the topics no
           further
         - topics: let each serve at least one question, and
           serve every question by at least one topic
         - terms: use only those from the tiers of the basis,
           those the case statement declares, and general
           language

      .. seealso::

         - :term:`Answer [pr. 715]`
         - :term:`Question [pr. 715]`
         - :term:`Topic [pr. 715]`


   Finding: Record [pr. 715]

      |do|

         - element of the basis: record a finding for each
           that the answer touches, with its verdict and a
           pointer to the topic that supports it
         - verdict: choose "fails" if the element gives a
           wrong or contradictory result, "gap" if the basis
           lacks what the case needs, and "open" if the case
           raises a question the basis cannot settle
         - gap: leave unsupplied; what it reveals belongs to
           the document that lacks it

      .. seealso::

         - :term:`Finding [pr. 715]`
         - :term:`Topic [pr. 715]`
         - :term:`Verdict [pr. 715]`


   Outlook: Write [pr. 715]

      |do|

         - outlook: record what the case suggests beyond its
           lattice, without verdicts
         - outlook: leave out if the case suggests nothing
           beyond its lattice

      .. seealso::

         - :term:`Outlook [pr. 715]`
         - :term:`Verdict [pr. 715]`


   Case Study: Verify [pr. 715]

      |do|

         - case statement: check that it has one or more
           questions, each asking how an agent performs the
           action of a capability, and at most one
           prerequisite they share
         - topics: check that each serves at least one
           question, and that each question is served by at
           least one topic
         - findings: check that each gives a verdict on one
           element of the basis and points to the topic that
           supports it
         - basis: check that all its documents are connected
           through bases

      .. seealso::

         - :term:`Case Statement [pr. 715]`
         - :term:`Case Study [conv. 433]`
         - :term:`Finding [pr. 715]`
         - :term:`Topic [pr. 715]`


Methods for More Than One Document Type
------------------------------------------------------------

.. glossary::

   Purpose: Write [pr. 715]

      In a convention or a practice.

      |do|

         - purpose: name what the document defines, in one or
           two sentences

      .. seealso::

         - :term:`Purpose [pr. 715]`


   Entry: Write [pr. 715]

      Implements capability 2. In a convention or a
      practice.

      |do|

         - term: write an entry for it in a convention if it
           is needed to understand what the system is, and in
           a practice if it is needed to write or check a
           document
         - entry: let it answer "what is it?" in a convention,
           and "what does it consist of, and what goes
           where?" in a practice
         - reliance: check that it lies within the document's
           own entries, the tiers of its basis, trusted tiers
           and general language, and otherwise report the
           missing term as a gap in the basis

      |impel|

         - facet: write

      .. seealso::

         - :term:`Entry [pr. 715]`
         - :term:`Facet: Write [pr. 715]`
         - :term:`Reliance [pr. 715]`


   Facet: Write [pr. 715]

      In a convention or a practice.

      |do|

         - entry: give it only the facets that apply to its
           term, in the order is, contributes, includes, obeys
         - obeys facet: write each rule as one element that
           begins with "must", "must not" or "may"
         - entry: close with a see also facet

      .. seealso::

         - :term:`Entry [pr. 715]`
         - :term:`Facet [pr. 715]`
         - :term:`Obeys [pr. 715]`
         - :term:`See Also [pr. 715]`


   Step: Write [pr. 715]

      In a convention or a practice.

      |do|

         - steps: list under a do part, in order; a
           convention may number its steps instead
         - step: write as "term: action"
         - step whose result a later step uses: end with "--
           as {name}", and use {name} in the later step
         - procedures that the method enables: list under an
           impel part, if there are any

      .. seealso::

         - :term:`Do [pr. 715]`
         - :term:`Impel [pr. 715]`
         - :term:`Step [pr. 715]`
         - :term:`Step Reference [pr. 715]`


   Dependency: Point To [pr. 715]

      |do|

         - dependency: point to its entry in the see also
           facet of each definition that relies on it
         - pointer: let it carry the suffix of its entry,
           "[conv. NNN]" for a convention and "[pr. NNN]" for
           a practice

      .. seealso::

         - :term:`Dependency [pr. 715]`
         - :term:`See Also [pr. 715]`


   References: Write [pr. 715]

      |do|

         - origin: in a proposition, list as a link without a
           rubric
         - other documents: list each under the rubric of its
           kind, in the order Basis, Trust, Notation, Used by,
           and leave out a rubric that lists no document

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Notation [pr. 715]`
         - :term:`Origin [pr. 715]`
         - :term:`References [pr. 715]`
         - :term:`Trust [pr. 715]`
         - :term:`Used By [pr. 715]`


   Term: Verify [pr. 715]

      Implements capability 4.

      |do|

         - document: verify against its own type, reading no
           documents other than those listed in its references
         - terms of the document: check that each is declared
           in its own entries or in a tier of its basis or
           trust, or is general language; in a proposition,
           foundation terms are allowed, too
         - any other term: treat as an error

      .. seealso::

         - :term:`Basis [pr. 715]`
         - :term:`Foundation Term [conv. 433]`
         - :term:`References [pr. 715]`
         - :term:`Trust [pr. 715]`


   Level Of Detail: Read [pr. 715]

      Implements capability 5.

      |do|

         - suffix of the term's entry: read; "[conv. NNN]"
           names a convention, "[pr. NNN]" a practice -- as
           {document type}
         - level of detail: take the position of {document
           type} in the order
         - term without a suffix: read as general language or
           as a foundation term of the proposition, which is
           the most general level

      .. important::

         Because a pointer carries the suffix of its entry,
         the level of every dependency can be read without
         opening the document that declares it.

      .. seealso::

         - :term:`Dependency [pr. 715]`
         - :term:`Foundation Term [conv. 433]`
         - :term:`Level Of Detail [conv. 433]`
         - :term:`Order [conv. 433]`


|h.ref|
============================================================

.. rubric:: Basis

- :ref:`writing-precisely.convention.433`
- :ref:`writing-precisely.proposition.169`

.. rubric:: Trust

- :ref:`writing-precisely.convention.274`


|h.page-info|
============================================================

.. include:: tables/page-info.practice.715.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
