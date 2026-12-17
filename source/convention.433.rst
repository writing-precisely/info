.. _writing-precisely.convention.433:

------------------------------------------------------------
Document Types of a Closed Term System
------------------------------------------------------------

.. highlights:: Purpose

   This convention defines the document types that implement
   :ref:`writing-precisely.proposition.169` conceptually and
   the order they constitute.

Definitions
============================================================

.. glossary::
   :sorted:

   Case Study [conv. 433]

      |is| a document type that applies propositions,
      conventions and practices to a case

      |contributes| order: by drawing conclusions about the
      documents it applies

      .. seealso::

         - :term:`Convention [conv. 433]`
         - :term:`Document Type [conv. 433]`
         - :term:`Order [conv. 433]`
         - :term:`Practice [conv. 433]`
         - :term:`Proposition [conv. 433]`


   Closed Term System [conv. 433]

      |is| a catalogue of terms

      |obeys| must define every term through other terms of
      the catalogue or through terms of more general document
      types

      .. seealso::

         - :term:`Document Type [conv. 433]`
         - :term:`Term [conv. 274]`


   Convention [conv. 433]

      |is| a document type that implements the solution of a
      proposition conceptually

      |contributes| order: by defining the terms of a closed
      term system

      |obeys| may use foundation terms where its own terms
      are not enough

      .. seealso::

         - :term:`Closed Term System [conv. 433]`
         - :term:`Document Type [conv. 433]`
         - :term:`Foundation Term [conv. 433]`
         - :term:`Order [conv. 433]`
         - :term:`Proposition [conv. 433]`


   Document [conv. 433]

      |is| an instance of a document type

      .. seealso::

         - :term:`Document Type [conv. 433]`


   Document Type [conv. 433]

      |is| a kind of text

      |contributes| order: by giving the terms of its
      instances one level of detail

      |obeys| must define, in all its instances, terms of one
      level of detail

      .. seealso::

         - :term:`Document [conv. 433]`
         - :term:`Level Of Detail [conv. 433]`
         - :term:`Order [conv. 433]`


   Foundation Term [conv. 433]

      |is| a term that a proposition introduces without
      defining it

      |contributes| closed term system: by ending the chain
      of definitions in terms whose meaning rests on what
      the reader already knows

      |obeys|

         - must not be general language
         - must not be defined in another document that the
           proposition relies on
         - must be introduced only in a proposition

      .. seealso::

         - :term:`Closed Term System [conv. 433]`
         - :term:`Proposition [conv. 433]`
         - :term:`Term [conv. 274]`


   Level Of Detail [conv. 433]

      |is| the degree of generality of a term relative to the
      other terms of a closed term system

      |obeys| must be exactly one for each term

      .. seealso::

         - :term:`Closed Term System [conv. 433]`
         - :term:`Document Type [conv. 433]`


   Order [conv. 433]

      |is| an arrangement of document types, from the most
      general level of detail to the most specific

      |contributes| closed term system: by letting the tiers
      of the documents of its document types form one

      |includes|

         - proposition
         - convention
         - practice
         - case study

      .. seealso::

         - :term:`Case Study [conv. 433]`
         - :term:`Closed Term System [conv. 433]`
         - :term:`Convention [conv. 433]`
         - :term:`Document Type [conv. 433]`
         - :term:`Level Of Detail [conv. 433]`
         - :term:`Practice [conv. 433]`
         - :term:`Proposition [conv. 433]`
         - :term:`Tier [conv. 433]`


   Practice [conv. 433]

      |is| a document type that prepares the solution of a
      proposition for implementation

      |contributes| order: by giving concrete answers within
      the terms of one or more conventions

      |obeys| must state how conflicting names of its
      conventions are resolved

      .. seealso::

         - :term:`Convention [conv. 433]`
         - :term:`Document Type [conv. 433]`
         - :term:`Order [conv. 433]`
         - :term:`Proposition [conv. 433]`


   Proposition [conv. 433]

      |is| a document type that states a problem and its
      solution in general form

      |contributes| order: by introducing the foundation
      terms of a closed term system

      .. seealso::

         - :term:`Closed Term System [conv. 433]`
         - :term:`Document Type [conv. 433]`
         - :term:`Foundation Term [conv. 433]`
         - :term:`Order [conv. 433]`


   Tier [conv. 433]

      |is| the catalogue of terms that one document defines

      |obeys| must be a closed term system

      .. seealso::

         - :term:`Closed Term System [conv. 433]`
         - :term:`Document [conv. 433]`


Methods
============================================================

.. glossary::
   :sorted:

   Term: Define [conv. 433]

      |do|

         - term: relate to other terms of the same document
         - term: where that is impossible, relate to terms of
           the more general document types in the order

      .. seealso::

         - :term:`Document [conv. 433]`
         - :term:`Document Type [conv. 433]`
         - :term:`Order [conv. 433]`
         - :term:`Term [conv. 274]`


|h.ref|
============================================================

.. rubric:: Basis

- :ref:`writing-precisely.proposition.169`

.. rubric:: Trust

- :ref:`writing-precisely.convention.274`


|h.page-info|
============================================================

.. include:: tables/page-info.convention.433.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
