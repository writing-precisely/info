.. _writing-precisely.practice.277:

------------------------------------------------------------
Keel
------------------------------------------------------------

.. highlights:: Purpose

   `Keel` writes data as lines of text that a person reads
   at a glance and a parser classifies line by line, with no
   quoting and no escaping.

   It implements :ref:`writing-precisely.proposition.313`
   through :ref:`writing-precisely.convention.325` and
   supports layers 1 and 2. A line ends a record and a
   vertical bar ends a name; nothing else is syntax.

   This suits configuration files and short structured notes
   that people edit by hand and keep under version control.

Definitions
============================================================

.. glossary::
   :sorted:

   Keel [pr. 277]

      |is| an implementation

      |obeys|

         - must support layer 1 and layer 2 of its
           basis convention
         - must use only the separators that this practice
           defines: a Keel file cannot declare other
           separators

      .. important::

         Layer 1 is the simplest possible syntax, and layer 2
         expands on what layer 1 can already spell. Layer 2
         probably exhausts every reasonable possibility.
         Further possibilities, such as custom separators or
         more detailed parsing, may be added with caution,
         to complement the design without losing the shape of
         the system.

      .. important::

         Keel has no third-level separator. The plain shape
         spells every record of layers 1 and 2; a third-level
         separator would only add a second spelling of
         records that already have one.

      .. seealso::

         - :term:`Catalogue [pr. 277]`
         - :term:`Implementation [conv. 325]`
         - :term:`Keel File [pr. 277]`
         - :term:`Layer [conv. 325]`
         - :term:`Parent [conv. 325]`


   Keel File [pr. 277]

      |is| data stored in a file

      |obeys|

         - must be read entirely at one layer: at layer 2,
           unless its producer and its consumer agree on
           layer 1
         - must be encoded in UTF-8, unless its producer and
           its consumer agree on another encoding

      .. important::

         Layer 2 is a safe default: data written for layer 1
         reads the same at layer 2. Layer 1 is for a producer
         and a consumer that want the stricter reading.

      .. admonition:: Example: layer 1

         ::

            user  | That's it
            agent | Would you like an extra side of guacamole?
            user  | Yes
            steps |
                  | confirms the cart contents
                  | provides the total and pickup time
                  | asks for payment confirmation
                  |

      .. admonition:: Example: layer 2, a mixed sequence

         ::

            server |
            host   | example.org
            port   | 8080
                   | up and running
                   |

         Associations and items may stand in any order; the
         order in which they are written is kept.

      .. admonition:: Example: layer 2

         ::

            | confirmation flow for pickup orders
            update         |
            implementation |
            task           | combine confirmations
            when user      | proceeds to checkout
            then agent     || gives summary, total and pickup time
                           | asks for one confirmation
                           |
                           |
                           |

      .. seealso::

         - :term:`Data [conv. 325]`
         - :term:`Keel Configuration [pr. 277]`
         - :term:`Layer 1 [conv. 325]`
         - :term:`Layer 2 [conv. 325]`


   Keel Configuration [pr. 277]

      |is| a Keel file that holds the settings agreed
      between a producer and a consumer, such as the
      encoding, the end of a line and the treatment of
      padding

      |obeys|

         - must be encoded in UTF-8
         - must be read with the default settings of this
           practice
         - may be exchanged by a producer and a consumer as
           part of a handshake

      .. important::

         This revision does not define the names of the
         settings. Until it does, a producer and a consumer
         that exchange a ~ agree on the names themselves.

      .. important::

         Keel offers the handshake as an option and does not
         prescribe it: given how layer 1 and layer 2 are
         declared, neither of them can define it.

      .. seealso::

         - :term:`Keel File [pr. 277]`
         - :term:`Padding [pr. 277]`
         - :term:`Primary Separator [pr. 277]`


   Primary Separator [pr. 277]

      |is| a primary separator

      |obeys|

         - must be the end of a line: ``\n`` or ``\r\n``
         - must be ``\n`` only, when the producer and the
           consumer agree on that strict limitation
         - may be left out after the last record of a file

      .. seealso::

         - :term:`Primary Separator [conv. 325]`


   Secondary Separator [pr. 277]

      |is| a secondary separator

      |obeys| must be a vertical bar (``|``)

      .. seealso::

         - :term:`Secondary Separator [conv. 325]`


   Padding [pr. 277]

      |is| whitespace around names, values and separators

      |obeys|

         - must belong to the reading mode
         - must include the leading and the trailing
           whitespace of a value: a value has no meaningful
           whitespace at its edges
         - may be removed, or treated differently, in the
           writing and the storage modes

      .. seealso::

         - :term:`Close All [pr. 277]`
         - :term:`Mode [pr. 277]`


   Close All [pr. 277]

      |is| a close all

      |obeys|

         - must be spelled as a blank line
         - must also be read from a line that holds only
           whitespace

      .. important::

         A difference that nobody can see must not change
         the meaning: a line of spaces is a blank line.

      .. important::

         A blank line is not padding: it is a run of primary
         separators and closes every open sequence, at
         layer 1 and at layer 2.

      .. seealso::

         - :term:`Close All [conv. 325]`
         - :term:`Padding [pr. 277]`


   Comment [pr. 277]

      |is| a comment

      |obeys| must be spelled ``| V`` on a line where no
      sequence is open

      .. admonition:: Example

         ::

            | connection settings
            server |
            host   | example.org
            port   | 8080
                   |
            | the port must be open in the firewall

      .. seealso::

         - :term:`Comment [conv. 325]`
         - :term:`Keel File [pr. 277]`


   Start With First Item [pr. 277]

      |is| a start with first item

      |obeys| must be spelled ``N || V``

      .. admonition:: Example

         ::

            turns || one
                  | two
                  |

      .. seealso::

         - :term:`Start With First Item [conv. 325]`


   Mode [pr. 277]

      |is| one of the following modes:

         - reading
         - writing
         - storage

      |obeys| may change the spelling, for example the
      padding or the end of a line, but never the records

      .. seealso::

         - :term:`Mode [conv. 325]`
         - :term:`Mode: Convert [conv. 325]`
         - :term:`Padding [pr. 277]`


   Skip [pr. 277]

      |is| the handling of a skippable record

      |obeys|

         - must leave the record out of the data, and read
           the rest of the file as if the record were absent
         - must leave the parse status unchanged: a skipped
           record carries no data, so nothing is lost
         - may be reported by the reader, with the number and
           the content of the line

      .. seealso::

         - :term:`Catalogue [pr. 277]`
         - :term:`Construct Status: Impossible [conv. 325]`
         - :term:`Error [pr. 277]`


   Error [pr. 277]

      |is| the handling of an error

      |obeys|

         - must leave the record out of the data, as a skip
           does, and read on with the next line
         - must be reported by the reader, with the number and
           the content of the line
         - must set the parse status to *parsed with errors*

      .. important::

         Here Keel differs from the established formats. A
         JSON parser that meets a fault cannot tell where the
         next value begins, so it rejects the whole document.
         A Keel reader reads line by line and knows where
         every record begins, so a bad line costs only
         itself. The number of the line is always at hand.

      .. important::

         Leaving out a refused line can change how the lines
         after it are read. When the line would have opened a
         nested sequence, its members join the enclosing
         sequence, and its sequence end closes the enclosing
         one. The parse status warns the consumer that the
         data may differ from what the producer meant, and
         the details of the error tell it where.

      .. admonition:: Example: a refused line at layer 1

         ::

            1  name  | Lab69
            2  tags  |
            3  || orphan
            4        | local
            5        |

         The line numbers are not part of the file. A reader
         leaves out line 3, reads ``tags`` with the item
         ``local``, and returns the parse status *parsed with
         errors* with the error details line 3 and
         ``|| orphan``.

      .. seealso::

         - :term:`Catalogue [pr. 277]`
         - :term:`Construct Status: Undefined [conv. 325]`
         - :term:`Parse Status [pr. 277]`
         - :term:`Skip [pr. 277]`


   Parse Status [pr. 277]

      |is| the outcome that a reader returns together with
      the data:

         - *parsed*: no record raised an error
         - *parsed with errors*: at least one record raised an
           error

      |obeys|

         - must be returned with the data of every Keel file
         - must be returned, when it is *parsed with errors*,
           with the number and the content of every line that
           raised an error

      .. seealso::

         - :term:`Error [pr. 277]`
         - :term:`Keel File: Read [pr. 277]`
         - :term:`Skip [pr. 277]`


   Catalogue [pr. 277]

      |is| a catalogue

      |obeys|

         - must inherit every construct status of the
           catalogue of :ref:`writing-precisely.convention.325`
         - must state how Keel handles each record construct
           that is undefined, unsupported, impossible or
           excluded
         - must skip a record from which no meaning can ever
           be extracted: an impossible or an excluded one
         - must raise an error on a record that may receive a
           meaning later: an undefined or an unsupported one

      .. important::

         Keel skips what can never mean anything, and
         refuses what may mean something later. A skipped
         record loses nothing, because it carries no data. A
         record that a later layer, or a later version of
         Keel, may define is refused and reported, so that a
         reader never silently misreads data written for a
         reader that knows more.

      .. list-table::
         :header-rows: 1
         :widths: 50 20 30

         * - Record construct
           - Construct status
           - Keel handling
         * - record without a vertical bar
           - impossible
           - skip
         * - comment (``| V`` outside a sequence), in a file
             read at layer 1
           - unsupported
           - error
         * - sequence end outside a sequence (``|``)
           - impossible
           - skip
         * - empty sequence (``N |`` followed by ``|``)
           - excluded
           - skip both records
         * - start with first item without a value (``N ||``),
             which reads as an empty sequence
           - excluded
           - skip
         * - anonymous start with first item (``|| V``)
           - undefined
           - error
         * - start with first item whose value begins with
             a vertical bar (``N ||| V``)
           - undefined
           - error
         * - association (``N | V`` inside a sequence), in
             a file read at layer 1
           - unsupported
           - error
         * - start with first item (``N || V``), in a file
             read at layer 1
           - unsupported
           - error
         * - nested sequence start (``N |`` inside a
             sequence), in a file read at layer 1
           - unsupported
           - error
         * - nested start with first item (``N || V`` inside a
             sequence), in a file read at layer 1
           - unsupported
           - error

      .. important::

         An empty sequence is known to be empty only when its
         sequence end arrives. The reader holds the sequence
         start until the first member or the sequence end
         arrives, and then keeps or skips both.

      .. seealso::

         - :term:`Catalogue [conv. 325]`
         - :term:`Construct Status [conv. 325]`
         - :term:`Error [pr. 277]`
         - :term:`Skip [pr. 277]`
         - :term:`Undefined Construct: Resolve [conv. 325]`


Examples
============================================================

Each example names the layer it needs. A file that needs
layer 1 reads the same at layer 2.

.. rubric:: Settings (layer 1)

::

   name    | Lab69
   version | 0.1
   owner   | research team

Three pairs. Whitespace around names, values and the
vertical bar is padding, so the bars may be aligned or not.

.. rubric:: A list (layer 1)

::

   tags |
        | plain text
        | configuration
        | local
        |

A sequence start, three items and a sequence end. At layer
1 a sequence holds items only, so it is always a list.

.. rubric:: Names may repeat (layer 1)

::

   step | collect findings
   step | group them
   step | publish

Data is a sequence, not a map: the three pairs keep their
order, and none of them replaces another.

.. rubric:: A value may contain the vertical bar (layer 1)

::

   pattern | a|b|c
   command | grep "x | y" notes.txt

Only the first vertical bar ends the name. The value of
``pattern`` is ``a|b|c``, with no quoting and no escaping.

.. rubric:: A blank line closes what is open (layer 1)

::

   fruits |
          | apples
          | pears

   vegetables |
              | carrots
              |

The blank line closes ``fruits``, so ``vegetables`` starts at
the top level. Closing ``fruits`` with ``|`` would mean the
same.

.. rubric:: There is no empty value (layer 1)

::

   title  |
   author | Ada

``title |`` is not a pair with an empty value: it opens a
sequence. ``author | Ada`` then stands inside that sequence,
which layer 1 does not support, so a reader at layer 1
reports an error. To say that the title is unknown, leave
the record out:

::

   author | Ada

.. rubric:: An object (layer 2)

::

   server |
   host   | example.org
   port   | 8080
          |

A sequence that holds associations. For comparison, JSON
writes the same data as
``{"server": {"host": "example.org", "port": "8080"}}``;
in Keel the port is characters too, as every value is.

.. rubric:: Nesting (layer 2)

::

   server |
   host   | example.org
   tls    |
   cert   | /etc/keel/cert.pem
   key    | /etc/keel/key.pem
          |
   port   | 8443
          |

``tls |`` inside ``server`` starts a nested sequence; the first
``|`` closes ``tls``, the second closes ``server``. Slashes in a
value are ordinary characters.

.. rubric:: A mixed sequence (layer 2)

::

   server |
   host   | example.org
   port   | 8080
          | up and running
          |

Associations and an item in one sequence, in any order;
the order written is kept. JSON has no direct equivalent:
its objects hold only named members and its arrays only
unnamed ones.

.. rubric:: A sequence that starts with its first item (layer 2)

::

   colours || red
           | green
           | blue
           |

``colours || red`` opens ``colours`` and adds ``red`` in one
record. It reads the same as ``colours |`` followed by
``| red``.

.. rubric:: Several sequences of the same kind (layer 2)

::

   servers |
   server  |
   host    | a.example.org
           |
   server  |
   host    | b.example.org
           |
           |

Two nested sequences with the same name inside ``servers``.
Names may repeat at every level.

.. rubric:: Comments (layer 2)

::

   | database settings
   db   |
   host | localhost
   port | 5432
        |
   | the replica is configured separately

A record that starts with a vertical bar is a comment only
where no sequence is open. Inside a sequence the same
record is an item and belongs to the data:

::

   db   |
   host | localhost
        | primary only
        |

Here ``primary only`` is an item of ``db``, not a comment.

.. rubric:: Records that carry their own context (layer 1)

::

   1042 | 2 tacos
   1042 | 1 guacamole
   1043 | 3 burritos

Where a stream may lose records, the data can avoid
sequences altogether: each pair names the order it belongs
to, so no lost sequence end can move a record into the
wrong group.

.. rubric:: Records that Keel skips or refuses

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Line
     - What a reader does
   * - ``just some words``
     - skips it: a record without a vertical bar has no
       meaning
   * - ``|`` where no sequence is open
     - skips it: there is no sequence to close
   * - ``notes |`` followed by ``|``
     - skips both: an empty sequence carries nothing
   * - ``|| orphan``
     - leaves it out and reports an error: a sequence without
       a name may receive a meaning in a later layer
   * - ``port | 8080`` inside a sequence, read at layer 1
     - leaves it out and reports an error: the file needs
       layer 2

A skipped line leaves the parse status *parsed*. A line that
raises an error makes it *parsed with errors*, and the
reader reports the number and the content of the line.


Methods
============================================================

.. glossary::
   :sorted:

   Keel File: Read [pr. 277]

      |do|

         - layer: take from the agreement between the
           producer and the consumer, or take layer 2 when
           there is none -- as {layer}
         - keel file: split at the ends of lines -- as {lines}
         - padding: remove from each of {lines}, so that a
           line that holds only whitespace becomes a blank
           line
         - {lines}: read as data at {layer}, leaving out each
           record that is skipped or raises an error -- as
           {data}
         - errors: collect the number and the content of each
           line that raised an error -- as {errors}
         - parse status: set to *parsed* when {errors} is
           empty, and to *parsed with errors* otherwise -- as
           {status}
         - {data}: return together with {status} and {errors}

      .. seealso::

         - :term:`Data: Read [conv. 325]`
         - :term:`Error [pr. 277]`
         - :term:`Parse Status [pr. 277]`


   Mode: Convert [pr. 277]

      |do|

         - keel file: read in the source mode -- as {records}
         - {records}: write in the target mode, choosing the
           spelling of that mode
         - records: compare with {records}, and reject the
           conversion when they differ

      .. seealso::

         - :term:`Keel File: Read [pr. 277]`
         - :term:`Mode: Convert [conv. 325]`


|h.ref|
============================================================

.. rubric:: Basis

- :ref:`writing-precisely.convention.325`
- :ref:`writing-precisely.proposition.313`

.. rubric:: Notation

- :ref:`writing-precisely.practice.804`

.. rubric:: Used by

- :ref:`writing-precisely.practice.681`


|h.page-info|
============================================================

.. include:: tables/page-info.practice.277.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
