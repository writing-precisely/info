.. _writing-precisely.convention.325:

------------------------------------------------------------
Simple Data Storage Model
------------------------------------------------------------

.. highlights:: Purpose

   This convention defines the simplest possible model for
   writing, storing and transmitting data. Expressiveness is
   sacrificed on purpose: the vocabulary is small enough that
   information gets its structure naturally. Data that does
   not fit is a sign that the data (and probably the code)
   needs refactoring, not that the model needs to grow.

   The model builds every capability from two separators by
   exhausting the combinations of a name, a value and the
   separators, and never by adding syntax. Simplicity does
   not remove complexity: it moves it into the parser.

Definitions
============================================================

.. glossary::
   :sorted:

   Association [conv. 325]

      |is| a record construct: a name, the secondary
      separator, a value and the primary separator inside
      an open sequence (``NTV$``)

      |contributes| sequence: by giving one of its members
      a name

      |obeys| must be defined at layer 2

      .. important::

         An ~ turns a list into a structure: once a sequence
         holds a named member, it is no longer a list.

      .. seealso::

         - :term:`Layer 2 [conv. 325]`
         - :term:`Member [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Pair [conv. 325]`
         - :term:`Record Construct [conv. 325]`


   Catalogue [conv. 325]

      |is| the table of every possible record construct with
      its construct status at each layer

      |contributes| implementation: by giving the overview
      of its capabilities

      |includes|

         - record constructs
         - construct statuses
         - layers

      |obeys|

         - must be carried in full by this convention and by
           every implementation
         - must list every record construct, including those
           that no layer defines

      The ~ of this convention:

      .. list-table::
         :header-rows: 1
         :widths: 30 14 20 18 18

         * - Record construct
           - Spelling
           - Parser state
           - Layer 1
           - Layer 2
         * - pair
           - ``NTV$``
           - outside a sequence
           - defined
           - defined
         * - sequence start
           - ``NT$``
           - outside a sequence
           - defined
           - defined
         * - start with first item
           - ``NTTV$``
           - outside a sequence
           - unsupported
           - defined
         * - item
           - ``TV$``
           - inside a sequence
           - defined
           - defined
         * - association
           - ``NTV$``
           - inside a sequence
           - unsupported
           - defined
         * - sequence end
           - ``T$``
           - inside a sequence
           - defined
           - defined
         * - close all
           - ``$$``
           - any
           - defined
           - defined
         * - nested sequence start
           - ``NT$``
           - inside a sequence
           - unsupported
           - defined
         * - nested start with first item
           - ``NTTV$``
           - inside a sequence
           - unsupported
           - defined
         * - comment
           - ``TV$``
           - outside a sequence
           - unsupported
           - defined
         * - end outside a sequence
           - ``T$``
           - outside a sequence
           - impossible
           - impossible
         * - record without a secondary separator
           - ``N$``
           - any
           - impossible
           - impossible
         * - anonymous start with first item
           - ``TTV$``
           - any
           - undefined
           - undefined
         * - start with first item whose value begins with the secondary separator
           - ``NTTTV$``
           - any
           - undefined
           - undefined
         * - start with first item without a value, which reads as an empty sequence
           - ``NTT$``
           - any
           - excluded
           - excluded
         * - empty sequence
           - ``NT$ T$``
           - any
           - excluded
           - excluded

      .. important::

         Spellings use the notation of
         :ref:`writing-precisely.convention.162`. A
         secondary separator after the dividing separator
         belongs to the value, unless it immediately follows
         the dividing separator: that spelling starts a
         sequence with its first item, so a value never
         begins with the secondary separator.

      .. important::

         A record construct belongs to the layer whose value
         it serves: layer 1 holds named values and lists,
         layer 2 holds structure. At layer 1 a sequence holds
         items only, so it is always a list.

      .. seealso::

         - :term:`Construct Status [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Layer [conv. 325]`
         - :term:`Record Construct [conv. 325]`


   Close All [conv. 325]

      |is| a record construct: a run of primary separators
      (``$$``)

      |contributes|

         - parser state: by closing every open sequence
         - data: by providing a resynchronisation point

      |obeys|

         - must be defined at layer 1
         - must have no effect when no sequence is open

      .. seealso::

         - :term:`Layer 1 [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Parser State [conv. 325]`
         - :term:`Primary Separator [conv. 325]`


   Comment [conv. 325]

      |is| a record construct: the secondary separator, a
      value and the primary separator outside a sequence
      (``TV$``)

      |contributes| data: by explaining it to the reader,
      without adding a value to any name or sequence

      |obeys|

         - must be defined at layer 2
         - must be kept by every mode, as every record is
         - must be passed over when values are read

      .. important::

         A ~ is an item with no sequence to belong to: its
         value belongs to the text, not to the data. Inside
         a sequence the same record is an item, so a ~ can
         stand only where no sequence is open. A parser that
         tracks sequence starts and sequence ends tells a ~
         from an item by the same rule by which it tells a
         pair from an association.

      .. seealso::

         - :term:`Item [conv. 325]`
         - :term:`Layer 2 [conv. 325]`
         - :term:`Mode [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Record Construct [conv. 325]`


   Construct Status [conv. 325]

      |is| one of the following:

         - defined
         - unsupported
         - undefined
         - impossible
         - excluded

      |contributes| catalogue: by stating, for each record
      construct, whether a layer gives it a meaning, and
      whether any meaning can be extracted from it

      |obeys| must be exactly one for each record construct
      at each layer

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Construct Status: Defined [conv. 325]`
         - :term:`Construct Status: Excluded [conv. 325]`
         - :term:`Construct Status: Impossible [conv. 325]`
         - :term:`Construct Status: Undefined [conv. 325]`
         - :term:`Construct Status: Unsupported [conv. 325]`


   Construct Status: Defined [conv. 325]

      |is| a construct status

      |contributes| record construct: by stating that it
      has a meaning at the given layer

      |obeys| must not be changed in meaning by an
      implementation

      .. seealso::

         - :term:`Construct Status [conv. 325]`
         - :term:`Implementation [conv. 325]`


   Construct Status: Unsupported [conv. 325]

      |is| a construct status

      |contributes|

         - catalogue of this convention: by showing how the
           record constructs are distributed across layers
         - catalogue of an implementation: by marking a record
           construct that its parent defines but the
           implementation does not handle

      |obeys| must come with a declaration of what the
      implementation does on encountering the record
      construct

      .. important::

         A ~ record construct is defined at a higher layer,
         not at the given one. New versions of this
         convention may change which record constructs are
         ~.

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Construct Status [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Layer [conv. 325]`


   Construct Status: Undefined [conv. 325]

      |is| a construct status

      |contributes| implementation: by marking a record
      construct from which a meaning can be extracted, but
      which no layer defines yet

      |obeys| must be resolved by every implementation as
      one of the following:

         - a distinct role
         - an error
         - a skippable record

      .. seealso::

         - :term:`Construct Status [conv. 325]`
         - :term:`Construct Status: Impossible [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Layer [conv. 325]`
         - :term:`Undefined Construct: Resolve [conv. 325]`


   Construct Status: Impossible [conv. 325]

      |is| a construct status

      |contributes| catalogue: by marking a record construct
      from which the logic of the model extracts no meaning
      at any layer

      |obeys|

         - must hold at every layer
         - must be handled by every implementation as an
           error or as a skippable record
         - must not be given a role by any implementation

      .. important::

         A record without a secondary separator is ~: with
         nothing to divide it, the record cannot tell a name
         from a value. A sequence end outside a sequence is
         ~: there is no sequence for it to close.

      .. seealso::

         - :term:`Construct Status [conv. 325]`
         - :term:`Construct Status: Undefined [conv. 325]`
         - :term:`Implementation [conv. 325]`


   Construct Status: Excluded [conv. 325]

      |is| a construct status

      |contributes| catalogue: by marking a record construct
      whose only meaning would be missing data

      |obeys| must not be defined by any implementation

      .. important::

         The model has no way to represent missing data. This
         is not a choice but a consequence of how the model
         extracts meaning: the absence of a name or a value
         already has a role in the structure, so no
         combination is left to mean that data is unknown. A
         record without a name or a value is not a pair. A
         sequence that holds no member, such as the empty
         sequence, would carry only missing data, so it is ~.

      .. important::

         The model also leaves out two things that are not
         record constructs:

         - data types: everything in data is characters, and
           reading a number from them is a best guess. Typing
           belongs to the contract between the producer and
           the consumer of the data.
         - escaping: not needed, because of the dividing
           separator.

      .. seealso::

         - :term:`Construct Status [conv. 325]`
         - :term:`Dividing Separator [conv. 325]`
         - :term:`Sequence [conv. 325]`


   Data [conv. 325]

      |is| an ordered sequence of records

      |contributes| mode: by being what every mode presents

      |includes|

         - records
         - primary separators

      |obeys|

         - must keep the order of its records: order is
           significant
         - must be read entirely at one layer

      .. important::

         ~ has no root and no end mark: when all records are
         properly constructed, nothing formally completes it.
         Nothing prevents a name from repeating, and nothing
         requires an order of names: ~ is a sequence, not a
         map.

      .. seealso::

         - :term:`Layer [conv. 325]`
         - :term:`Mode [conv. 325]`
         - :term:`Primary Separator [conv. 325]`
         - :term:`Record [conv. 325]`


   Depth [conv. 325]

      |is| the number of sequences open at the same time

      |contributes| parser state: by telling the parser how
      deep the nesting is

      |obeys|

         - must not be limited by this convention
         - may be limited by an implementation, which must
           declare the limit

      .. important::

         Practical limits come from maintainability and from
         the parser.

      .. seealso::

         - :term:`Nested Sequence [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Parser State [conv. 325]`


   Dividing Separator [conv. 325]

      |is| the first secondary separator in a record

      |contributes| value: by making every later secondary
      separator an ordinary character of the value, so that
      no escaping is needed

      |obeys|

         - must be read only once per record
         - must make a start with first item of the record
           when a secondary separator immediately follows it

      .. seealso::

         - :term:`Construct Status: Excluded [conv. 325]`
         - :term:`Secondary Separator [conv. 325]`
         - :term:`Value [conv. 325]`


   Extension Boundary [conv. 325]

      |is| the set of what an implementation may add to
      this convention

      |contributes| implementation: by limiting what it may
      decide on its own

      |includes|

         - concrete primary and secondary separators
         - resolutions of undefined record constructs
         - a third-level separator
         - modes, and padding within them
         - conventions for names or values
         - a limit of depth

      |obeys| must not allow an implementation to change
      the meaning of a defined record construct, to define
      an excluded one, or to give a role to an impossible
      one

      .. important::

         Metadata is not a concept of this convention. An
         implementation may offer it through its own
         conventions for names or values, such as a reserved
         name for a metadata sequence.

      ..
         REVIEW: marked "draft" in the previous version.

      .. seealso::

         - :term:`Construct Status: Undefined [conv. 325]`
         - :term:`Depth [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Mode [conv. 325]`
         - :term:`Third-Level Separator [conv. 325]`


   Implementation [conv. 325]

      |is| a practice that conforms to this convention

      |contributes| convention: by choosing concrete
      separators and resolving what the convention leaves
      open

      |includes|

         - parent
         - catalogue

      |obeys|

         - must inherit the catalogue and the construct
           statuses of its parent
         - must choose its primary and secondary separators
         - must resolve every undefined record construct
         - must declare how it handles every record
           construct that it marks unsupported
         - must not change the meaning of a defined record
           construct
         - must not define an excluded record construct
         - must handle every impossible record construct as
           an error or as a skippable record
         - must stay within the extension boundary

      |obeys| with respect to its parent:

         - may resolve what the parent leaves undefined
         - may support what the parent leaves unsupported
         - may declare a record construct that the parent
           defines as unsupported, with its handling

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Construct Status [conv. 325]`
         - :term:`Construct Status: Impossible [conv. 325]`
         - :term:`Extension Boundary [conv. 325]`
         - :term:`Parent [conv. 325]`
         - :term:`Practice [conv. 433]`


   Item [conv. 325]

      |is| a record construct: the secondary separator, a
      value and the primary separator inside an open
      sequence (``TV$``)

      |contributes| sequence: by adding one value to it

      |obeys| must be defined at layer 1

      .. seealso::

         - :term:`Layer 1 [conv. 325]`
         - :term:`Member [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Sequence [conv. 325]`


   Layer [conv. 325]

      |is| a set of record constructs that have the
      construct status defined

      |contributes|

         - catalogue: by placing each record construct at the
           level where it is defined
         - implementation: by letting it use the lowest ~
           it needs

      |obeys|

         - must only add: it must not change the meaning of
           what a lower ~ defines
         - must keep valid, with the same meaning, at every
           higher ~ the data that is valid at it
         - must classify records within the parser boundary
         - must be bounded by the value it brings
         - must need no more parser state than its value
           requires

      .. important::

         Which ~ applies is part of the contract between the
         producer and the consumer of data, not a property
         of the data.

      .. important::

         Deferred to layer 3:

         - multiline values as a distinct structure: a
           sequence can carry lines of text, but it is not a
           multiline value
         - a record that starts with a third-level separator
         - anonymous sequences

         The last two conflict with nesting as layer 2
         defines it.

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Data [conv. 325]`
         - :term:`Layer 1 [conv. 325]`
         - :term:`Layer 2 [conv. 325]`
         - :term:`Parser Boundary [conv. 325]`


   Layer 1 [conv. 325]

      |is| the lowest layer

      |contributes| data: by giving it named values and
      lists, with a trivial parser

      |includes|

         - pair
         - sequence start
         - item
         - sequence end
         - close all

      |obeys|

         - must need no parser state other than whether a
           sequence is open
         - must need, within a record, only the first
           secondary separator

      .. seealso::

         - :term:`Close All [conv. 325]`
         - :term:`Item [conv. 325]`
         - :term:`Layer [conv. 325]`
         - :term:`Pair [conv. 325]`
         - :term:`Parser State [conv. 325]`
         - :term:`Sequence [conv. 325]`


   Layer 2 [conv. 325]

      |is| the layer above layer 1

      |contributes| data: by giving it structure, and
      comments that explain it

      |includes|

         - layer 1
         - association
         - start with first item
         - nested sequence
         - comment

      |obeys|

         - must need no parser state other than the stack of
           open sequences
         - must need, within a record, no more than the
           number of secondary separators in a row

      .. important::

         A sequence may mix associations, items and nested
         sequences: lists and associations need no separate
         structures.

      .. seealso::

         - :term:`Association [conv. 325]`
         - :term:`Comment [conv. 325]`
         - :term:`Layer [conv. 325]`
         - :term:`Layer 1 [conv. 325]`
         - :term:`Nested Sequence [conv. 325]`
         - :term:`Start With First Item [conv. 325]`


   Member [conv. 325]

      |is| one of the following, inside a sequence:

         - an association
         - an item
         - a nested sequence

      |contributes| sequence: by being one of its parts

      .. seealso::

         - :term:`Association [conv. 325]`
         - :term:`Item [conv. 325]`
         - :term:`Nested Sequence [conv. 325]`
         - :term:`Sequence [conv. 325]`


   Mode [conv. 325]

      |is| a presentation of data, such as reading, writing
      or storage

      |contributes| implementation: by letting the same
      data be read, written and stored in different
      spellings

      |obeys|

         - must not lose data when converted into another
           ~
         - may change the spelling of records, but never the
           records

      .. important::

         Losslessness is about data, not about spelling: two
         spellings of the same records are the same data.

      .. seealso::

         - :term:`Data [conv. 325]`
         - :term:`Extension Boundary [conv. 325]`
         - :term:`Mode: Convert [conv. 325]`


   Name [conv. 325]

      |is| a sequence of characters

      |contributes| record: by naming its value or the
      sequence it starts

      |obeys|

         - must not be empty
         - must contain neither the primary nor the
           secondary separator
         - may repeat within data

      .. seealso::

         - :term:`Primary Separator [conv. 325]`
         - :term:`Record [conv. 325]`
         - :term:`Secondary Separator [conv. 325]`


   Nested Sequence [conv. 325]

      |is| a sequence started inside an open sequence by a
      sequence start (``NT$``) or by a start with first item
      (``NTTV$``)

      |contributes| sequence: by being its member

      |obeys|

         - must be defined at layer 2
         - must be closed by the next sequence end, which
           closes the innermost open sequence

      .. seealso::

         - :term:`Depth [conv. 325]`
         - :term:`Layer 2 [conv. 325]`
         - :term:`Member [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Sequence End [conv. 325]`
         - :term:`Start With First Item [conv. 325]`


   Open Sequence [conv. 325]

      |is| a sequence whose sequence end has not been
      encountered

      |contributes| parser state: by telling the parser
      that records belong to a sequence

      |obeys| must keep valid the members received so far:
      the sequence is not finished, but it is not broken

      .. important::

         In a stream, a lost sequence end leaves a sequence
         open, and only the receiver can detect it. A parser
         that starts at an arbitrary position cannot tell
         whether a sequence is open, so it can classify no
         record before the next close all. Close all is a
         resynchronisation point. Where data loss is
         a real risk or tracking is crucial, limit or avoid
         sequences and let each record carry its own context:

         ::

            seq name T     $
            seq id   T 123 $
            123      T item 1 $
            123      T item 2 $
            123      T item 3 $
            (sequence end not received)
                     T item 4 $
                     T item 5 $

         The last two records carry no ``123``, so the
         receiver can tell that they do not belong with the
         three records before them.

      .. seealso::

         - :term:`Close All [conv. 325]`
         - :term:`Parser State [conv. 325]`
         - :term:`Sequence [conv. 325]`
         - :term:`Sequence End [conv. 325]`


   Pair [conv. 325]

      |is| a record construct: a name, the secondary
      separator, a value and the primary separator outside
      a sequence (``NTV$``)

      |contributes| data: by associating a value with a
      name

      |obeys| must be defined at layer 1

      .. seealso::

         - :term:`Association [conv. 325]`
         - :term:`Layer 1 [conv. 325]`
         - :term:`Name [conv. 325]`
         - :term:`Value [conv. 325]`


   Parent [conv. 325]

      |is| one of the following:

         - this convention
         - another implementation

      |contributes| implementation: by passing it a catalogue
      and construct statuses to inherit

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Implementation [conv. 325]`


   Parser Boundary [conv. 325]

      |is| the set of questions a parser may ask to classify
      a record

      |contributes| layer: by keeping it a practical tool
      and not a theoretical possibility

      |includes| within a record:

         - Is there a name?
         - Is there a value?
         - Where is the first secondary separator? (layer 1)
         - How many secondary separators are there in a row?
           (layer 2)

      |includes| across records, from the parser state:

         - Is a sequence open? (layer 1)
         - How deep is the nesting? (layer 2)

      |obeys| must be extended only by a layer or an
      implementation that names the new question and
      justifies it

      .. seealso::

         - :term:`Depth [conv. 325]`
         - :term:`Layer [conv. 325]`
         - :term:`Parser State [conv. 325]`
         - :term:`Record [conv. 325]`


   Parser State [conv. 325]

      |is| what the records already read leave for
      classifying the next record

      |contributes| record: by letting it be classified as
      soon as it arrives

      |includes|

         - open sequences
         - depth

      |obeys| must be built only from records already read

      .. seealso::

         - :term:`Depth [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Parser Boundary [conv. 325]`


   Primary Separator [conv. 325]

      |is| a sequence of one or more characters

      |contributes| data: by marking where one record ends
      and the next begins

      |obeys|

         - must differ from the secondary separator
         - must neither contain the secondary separator nor
           be contained in it
         - must be chosen by an implementation

      .. seealso::

         - :term:`Data [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Record [conv. 325]`
         - :term:`Secondary Separator [conv. 325]`


   Record [conv. 325]

      |is| the content between two primary separators

      |contributes| data: by being its unit

      |includes| primary separator

      |obeys| must be classified as a record construct from
      its own content and the parser state left by the
      records before it, never by the records that follow

      A ~ may hold a name, secondary separators and a value,
      in that order.

      .. seealso::

         - :term:`Data [conv. 325]`
         - :term:`Name [conv. 325]`
         - :term:`Parser State [conv. 325]`
         - :term:`Record Construct [conv. 325]`
         - :term:`Secondary Separator [conv. 325]`
         - :term:`Value [conv. 325]`


   Record Construct [conv. 325]

      |is| a kind of record, given by which of a name, the
      secondary separators and a value it holds and by the
      parser state in which it appears

      |contributes| catalogue: by being its entry

      |obeys| must have one construct status at each layer

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Construct Status [conv. 325]`
         - :term:`Parser State [conv. 325]`
         - :term:`Record [conv. 325]`


   Secondary Separator [conv. 325]

      |is| a sequence of one or more characters

      |contributes| record: by marking where the name ends

      |obeys|

         - must differ from the primary separator
         - must neither contain the primary separator nor be
           contained in it
         - must be chosen by an implementation

      .. seealso::

         - :term:`Dividing Separator [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Name [conv. 325]`
         - :term:`Primary Separator [conv. 325]`


   Sequence [conv. 325]

      |is| a named, ordered group of members

      |contributes| data: by grouping values under one name

      |includes|

         - sequence start
         - members
         - sequence end

      |obeys| must hold at least one member

      .. seealso::

         - :term:`Construct Status: Excluded [conv. 325]`
         - :term:`Member [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Sequence End [conv. 325]`
         - :term:`Sequence Start [conv. 325]`


   Sequence End [conv. 325]

      |is| a record construct: the secondary separator and
      the primary separator inside an open sequence (``T$``)

      |contributes| sequence: by closing the innermost open
      sequence

      |obeys| must be defined at layer 1

      .. seealso::

         - :term:`Layer 1 [conv. 325]`
         - :term:`Nested Sequence [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Sequence [conv. 325]`


   Sequence Start [conv. 325]

      |is| a record construct: a name, the secondary
      separator and the primary separator outside a sequence
      (``NT$``)

      |contributes| sequence: by naming it and opening it

      |obeys| must be defined at layer 1

      .. seealso::

         - :term:`Layer 1 [conv. 325]`
         - :term:`Nested Sequence [conv. 325]`
         - :term:`Open Sequence [conv. 325]`
         - :term:`Sequence [conv. 325]`


   Start With First Item [conv. 325]

      |is| a record construct: a name, two secondary
      separators, a value and the primary separator
      (``NTTV$``)

      |contributes| sequence: by starting it and adding its
      first item in one record, as ``NT$`` followed by ``TV$``

      |obeys|

         - must be defined at layer 2
         - must start a nested sequence inside an open
           sequence

      .. seealso::

         - :term:`Dividing Separator [conv. 325]`
         - :term:`Item [conv. 325]`
         - :term:`Layer 2 [conv. 325]`
         - :term:`Nested Sequence [conv. 325]`
         - :term:`Sequence Start [conv. 325]`


   Third-Level Separator [conv. 325]

      |is| a sequence of one or more characters

      |contributes| implementation: by serving as shorthand
      that expands into records of this convention

      |obeys|

         - must be defined by an implementation, if one is
           used
         - must expand into records that this convention
           defines

      .. seealso::

         - :term:`Extension Boundary [conv. 325]`
         - :term:`Implementation [conv. 325]`
         - :term:`Mode [conv. 325]`


   Value [conv. 325]

      |is| a sequence of characters

      |contributes| record: by holding its data

      |obeys|

         - must not be empty
         - must not contain the primary separator
         - must take up the rest of the record after the
           dividing separator, or, in a start with first
           item, after the secondary separator that follows
           it
         - must not begin with the secondary separator
         - may contain the secondary separator

      .. seealso::

         - :term:`Dividing Separator [conv. 325]`
         - :term:`Primary Separator [conv. 325]`
         - :term:`Record [conv. 325]`
         - :term:`Start With First Item [conv. 325]`


Methods
============================================================

.. glossary::
   :sorted:

   Data: Read [conv. 325]

      |do|

         - layer: take from the contract between the
           producer and the consumer -- as {layer}
         - data: split at primary separators -- as {records}
         - records: classify each of {records} in order
         - record constructs: apply each by its construct
           status at {layer}

      |impel|

         - record: classify

      .. seealso::

         - :term:`Record: Classify [conv. 325]`


   Record: Classify [conv. 325]

      |do|

         - dividing separator: find in the record
         - name: check whether one precedes the dividing
           separator
         - value: check whether one follows the dividing
           separator, and whether a second secondary
           separator follows it immediately
         - parser state: read -- as {state}
         - record construct: look up in the catalogue for
           what the record holds and {state} -- as
           {construct}
         - parser state: update by {construct}

      |impel|

         - undefined construct: resolve

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Parser Boundary [conv. 325]`
         - :term:`Undefined Construct: Resolve [conv. 325]`


   Undefined Construct: Resolve [conv. 325]

      |do|

         - record construct: give it a distinct role, treat
           it as an error, or treat it as a skippable record
           -- as {resolution}
         - catalogue: record {resolution}

      .. seealso::

         - :term:`Construct Status: Undefined [conv. 325]`


   Implementation: Derive [conv. 325]

      |do|

         - parent: choose -- as {parent}
         - catalogue: inherit from {parent} with its construct
           statuses
         - primary and secondary separators: choose
         - undefined constructs: resolve each
         - impossible constructs: handle each as an error or
           as a skippable record
         - unsupported constructs: declare the handling of
           each
         - extensions: add within the extension boundary

      |impel|

         - undefined construct: resolve
         - mode: convert

      .. seealso::

         - :term:`Extension Boundary [conv. 325]`
         - :term:`Undefined Construct: Resolve [conv. 325]`


   Mode: Convert [conv. 325]

      |do|

         - data: read in the source mode -- as {records}
         - {records}: write in the target mode
         - records: compare with {records}, and reject the
           conversion when they differ

      .. seealso::

         - :term:`Data: Read [conv. 325]`
         - :term:`Mode [conv. 325]`


|h.ref|
============================================================

.. rubric:: Basis

- :ref:`writing-precisely.proposition.313`

.. rubric:: Notation

- :ref:`writing-precisely.convention.162`


|h.page-info|
============================================================

.. include:: tables/page-info.convention.325.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
