.. _writing-precisely.convention.162:

------------------------------------------------------------
Symbolic Notation for Records
------------------------------------------------------------

.. highlights:: Purpose

   This convention defines a symbolic notation for the
   records of :ref:`writing-precisely.convention.325`: one
   symbol for each element of a record, so that the shape of
   any record can be spelled without choosing concrete
   separators. The notation lets a catalogue list every
   possible record once, for this convention and for every
   implementation alike.

Definitions
============================================================

.. glossary::
   :sorted:

   Element [conv. 162]

      |is| one of the following parts of a record:

         - a name
         - a value
         - a secondary separator
         - a primary separator

      |contributes| spelling: by being what a symbol stands
      for

      .. seealso::

         - :term:`Name [conv. 325]`
         - :term:`Primary Separator [conv. 325]`
         - :term:`Record [conv. 325]`
         - :term:`Secondary Separator [conv. 325]`
         - :term:`Symbol [conv. 162]`
         - :term:`Value [conv. 325]`


   Literal [conv. 162]

      |is| concrete content written in a spelling in place
      of a symbol

      |contributes| spelling: by showing a record with
      concrete names, values or separators, as an example

      |obeys|

         - must stand for exactly the content it shows
         - must be told apart from a symbol by a rule that a
           conforming practice defines

      .. seealso::

         - :term:`Spelling [conv. 162]`
         - :term:`Symbol [conv. 162]`


   Notation [conv. 162]

      |is| a set of symbols with the rules for spelling
      records with them

      |contributes| catalogue: by giving each record construct
      a spelling that holds for every implementation

      |includes|

         - symbols
         - spellings

      |obeys|

         - must spell records without any concrete
           separator, except in a literal
         - must have no symbol for an optional or a repeated
           part: every combination that matters is spelled on
           its own

      .. important::

         The vocabulary of the model is small enough for its
         combinations to be listed one by one, and each one
         may matter for reasoning about the model. A symbol
         that merges several combinations into one spelling
         would hide the differences between them. A richer
         ~ may be added when more complex structures need
         it.

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Literal [conv. 162]`
         - :term:`Spelling [conv. 162]`
         - :term:`Symbol [conv. 162]`


   Spelling [conv. 162]

      |is| a sequence of symbols that shows the shape of one
      record

      |contributes| record construct: by showing which
      elements the record holds, and in which order

      |includes| symbols

      |obeys|

         - must show the elements in the order in which the
           record holds them
         - must leave out the symbol of every element that
           the record does not hold
         - must end with the symbol of the primary
           separator

      .. important::

         The notation has no symbol for a missing element:
         an element that a record does not hold is shown by
         leaving its symbol out. The omission is part of the
         shape. ``NT$`` and ``TV$`` differ only in what they
         leave out, and that difference is their meaning.

      .. seealso::

         - :term:`Element [conv. 162]`
         - :term:`Record Construct [conv. 325]`
         - :term:`Spelling Sequence [conv. 162]`
         - :term:`Symbol [conv. 162]`


   Spelling Sequence [conv. 162]

      |is| the spellings of records that follow one another,
      written in their order

      |contributes| record construct: by spelling one that
      spans more than one record, such as the empty sequence
      (``NT$ T$``)

      |obeys| must need nothing to tell where one spelling
      ends: each one ends with the symbol of the primary
      separator

      .. seealso::

         - :term:`Spelling [conv. 162]`
         - :term:`Symbol: Primary Separator [conv. 162]`


   Symbol [conv. 162]

      |is| a character that stands for one element

      |contributes| spelling: by marking where its element
      occurs in a record

      |obeys|

         - must stand for any content its element may hold,
           never for particular content
         - must stand for exactly one element
         - must differ from every other symbol
         - must never be part of the data it describes

      .. seealso::

         - :term:`Element [conv. 162]`
         - :term:`Literal [conv. 162]`
         - :term:`Symbol: Name [conv. 162]`
         - :term:`Symbol: Primary Separator [conv. 162]`
         - :term:`Symbol: Secondary Separator [conv. 162]`
         - :term:`Symbol: Value [conv. 162]`


   Symbol: Name [conv. 162]

      |is| a symbol

      |obeys| must be ``N`` and stand for a name

      .. seealso::

         - :term:`Name [conv. 325]`
         - :term:`Symbol [conv. 162]`


   Symbol: Value [conv. 162]

      |is| a symbol

      |obeys| must be ``V`` and stand for a value

      .. seealso::

         - :term:`Symbol [conv. 162]`
         - :term:`Value [conv. 325]`


   Symbol: Secondary Separator [conv. 162]

      |is| a symbol

      |obeys| must be ``T`` and stand for a secondary
      separator

      .. seealso::

         - :term:`Secondary Separator [conv. 325]`
         - :term:`Symbol [conv. 162]`


   Symbol: Primary Separator [conv. 162]

      |is| a symbol

      |obeys| must be ``$`` and stand for a primary separator

      .. seealso::

         - :term:`Primary Separator [conv. 325]`
         - :term:`Symbol [conv. 162]`


Methods
============================================================

.. glossary::
   :sorted:

   Record: Spell [conv. 162]

      |do|

         - record: list the elements it holds, in order --
           as {elements}
         - each of {elements}: write its symbol, or a
           literal for an example

      .. seealso::

         - :term:`Literal [conv. 162]`
         - :term:`Spelling [conv. 162]`


   Spelling: Read [conv. 162]

      |do|

         - each symbol: read as the element it stands for
         - each element whose symbol is left out: read as
           not held by the record
         - record construct: identify from the elements
           held and not held, and from the parser state

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Parser State [conv. 325]`
         - :term:`Spelling [conv. 162]`


|h.ref|
============================================================

.. rubric:: Basis

- :ref:`writing-precisely.proposition.313`

.. rubric:: Used by

- :ref:`writing-precisely.convention.325`


|h.page-info|
============================================================

.. include:: tables/page-info.convention.162.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
