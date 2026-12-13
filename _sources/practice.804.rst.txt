.. _writing-precisely.practice.804:

------------------------------------------------------------
Keel Symbolic Notation
------------------------------------------------------------

.. highlights:: Purpose

   This practice states how spellings of
   :ref:`writing-precisely.convention.162` are written in
   documents: how they are marked in text, how symbols are
   told apart from literals, and how an implementation
   spells its records with its own separators.

   It implements :ref:`writing-precisely.proposition.313`
   through :ref:`writing-precisely.convention.162`.

Definitions
============================================================

.. glossary::
   :sorted:

   Spelling [pr. 804]

      |is| a spelling

      |obeys|

         - must be written as an inline literal in running
           text: ``NTV$``
         - may hold whitespace between symbols for
           alignment; that whitespace is not part of the
           spelling

      .. seealso::

         - :term:`Spelling [conv. 162]`


   Spelling Sequence [pr. 804]

      |is| a spelling sequence

      |obeys| may separate its spellings with a single space:
      ``NT$ T$``

      .. seealso::

         - :term:`Spelling Sequence [conv. 162]`


   Literal [pr. 804]

      |is| a literal

      |obeys|

         - must be one of the following:

           - a word or phrase in lower case, such as
             ``seq name`` or ``item 1``
           - a concrete separator of an implementation, such
             as ``|``
           - a number

         - must not be a capital ``N``, ``V`` or ``T`` on its
           own, or a ``$`` on its own
         - must keep the whitespace inside it

      .. admonition:: Example

         ``seq id T 123 $`` spells a record whose name is
         ``seq id`` and whose value is ``123``.

      .. seealso::

         - :term:`Literal [conv. 162]`
         - :term:`Symbol [conv. 162]`


   Implementation Spelling [pr. 804]

      |is| a spelling in which the separators are written
      as literals: the concrete separators of one
      implementation, while names and values stay symbols

      |obeys|

         - must name the implementation whose separators it
           uses
         - may leave out the symbol of the primary separator
           when that separator is the end of a line

      .. list-table::
         :header-rows: 1
         :widths: 40 60

         * - Spelling
           - Implementation spelling in Keel
         * - ``NTV$``
           - ``N | V``
         * - ``NT$ TV$ T$``
           - ``N |``, then ``| V``, then ``|``
         * - ``NTTV$``
           - ``N || V``

      .. seealso::

         - :term:`Implementation [conv. 325]`
         - :term:`Literal [pr. 804]`
         - :term:`Spelling [pr. 804]`


Methods
============================================================

.. glossary::
   :sorted:

   Implementation Spelling: Write [pr. 804]

      |do|

         - record: spell by the notation -- as {spelling}
         - each separator symbol in {spelling}: replace with
           the concrete separator of the implementation
         - primary separator symbol: leave out when the
           implementation ends a record with the end of a
           line

      .. seealso::

         - :term:`Implementation Spelling [pr. 804]`
         - :term:`Record: Spell [conv. 162]`


|h.ref|
============================================================

.. rubric:: Basis

- :ref:`writing-precisely.convention.162`
- :ref:`writing-precisely.proposition.313`

.. rubric:: Used by

- :ref:`writing-precisely.practice.277`


|h.page-info|
============================================================

.. include:: tables/page-info.practice.804.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
