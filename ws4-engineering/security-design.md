# Q Token Security Design — Qplus-Engineering-Baseline-v1

Author: Shannon Gill (candidate design, Workstream 4)
Date: 17 December 2026
Status: CANDIDATE DESIGN. No Q Token cryptographic implementation is
established. This document specifies a design on established standards
for review and adjudication. It does not describe an existing
implementation.

## Basis

The Aegis reply of 7 December 2026 records:

- Q18: the Q Token is a proposed authorisation mechanism for controlling
  access to information states and connections. A definitive
  cryptographic implementation has not been established. Established
  cryptographic standards should be used rather than a proprietary
  cipher. The Q+ equation and Q Token mechanisms remain distinct.
- Q19: the trusted-host bypass fix is UNVERIFIED and is a security
  priority. A test that passes by confirming a bypass exists is a
  successful reproduction of a vulnerability, not proof of secure
  behaviour. This is release-blocking until independently verified.
- Q20: a formal threat model is outstanding. A complete threat model
  must identify assets, adversaries, trust boundaries, attack surfaces,
  security assumptions and residual risks.

## Design principles

1. Use established, publicly reviewed standards only. No proprietary
   cipher, no home-grown signature scheme, no custom key derivation.
2. Authorise at the protected resource. Host identity, network position
   or a "trusted host" label never grants access by itself.
3. Least privilege: every credential is scoped to named states,
   branches and operations, and expires.
4. Deny by default. Any verification failure, malformed credential or
   ambiguous state results in refusal.
5. Cryptographic agility: algorithm identifiers are explicit in every
   credential so algorithms can be replaced without redesign.

## Cryptographic profile (candidate)

| Security function | Candidate standard | Notes |
|---|---|---|
| Authenticated encryption (data at rest and payload protection) | AES-256-GCM | 256-bit keys, 96-bit random nonces, 128-bit tags. Nonce reuse under one key is prohibited; use a counter or random nonce with strict per-key message limits. |
| Alternative authenticated encryption | ChaCha20-Poly1305 | For platforms without AES hardware acceleration. One algorithm per deployment profile; both are not negotiated ad hoc per message. |
| Digital signatures | Ed25519 | Credential signing and audit-log signing. Private keys never leave their store. |
| Hashing | SHA-256 (default) or SHA-3-256 | One hash per deployment profile, named in the algorithm identifier. |
| Key derivation | HKDF (RFC 5869) | Separate derived keys per purpose using distinct info strings (encryption, signing, token identifier derivation). |
| Transport security | TLS 1.3 | Mutual authentication where both endpoints hold credentials; no fallback to earlier versions. |
| Authorisation credentials | Signed, scoped, expiring tokens (see credential format) | Short lifetimes, explicit scope, revocation checked at use. |
| Device key protection | Hardware-backed key storage where available | Platform keystore / secure enclave / TPM. Software-only storage is a recorded residual risk where hardware is unavailable. |
| Quantum-resistant migration research | ML-KEM (key establishment) and ML-DSA (signatures) | Research track only. Adoption requires a separate adjudicated decision; classical profile remains the baseline until then. |

Key management requirements:

- Keys are generated with a cryptographically secure random source.
- Signing keys and encryption keys are separate keys with separate
  lifecycles.
- Key rotation: scheduled rotation plus immediate rotation on suspected
  compromise. Retired verification keys remain available for verifying
  historical audit records, marked retired.
- Compromise recovery: revocation of all credentials issued under a
  compromised key, re-issuance under a new key, and an audit record of
  the event.

## Credential format (candidate)

Each Q Token credential is a signed structure containing at minimum:

| Field | Purpose |
|---|---|
| version | Credential format version |
| algorithm identifiers | Signature algorithm, hash algorithm, encryption algorithm where applicable |
| issuer | Identifier of the issuing authority |
| subject | Identifier of the holder (person, device or service) |
| audience | The resource or service the credential is valid for |
| scope | Explicit list of permitted operations on named states and branches (read, connect, write, administer — each granted separately) |
| issued-at / expires-at | Validity window; maximum lifetime set by policy (short-lived by default) |
| credential identifier | Unique value for revocation and audit correlation |
| nonce | Freshness value bound to the presentation context where replay is possible |
| signature | Ed25519 signature over all fields above |

Verification at the protected resource, in order:

1. Parse strictly; reject malformed or unknown-version credentials.
2. Verify the signature against a trusted, non-retired issuer key.
3. Check expiry and not-before against a trusted clock.
4. Check audience matches this resource.
5. Check scope covers the exact operation, state and branch requested.
6. Check revocation status for the credential identifier.
7. Check freshness (nonce or challenge response) where the channel does
   not already guarantee it.
8. Record the decision (allow or deny, with reason code) in the audit
   log.

Any failure at any step is a denial. There is no partial pass.

## Threat model

### Assets

- Information states and their historical versions.
- Connections between states and branches, and connection metadata.
- Q Token credentials and the keys that sign and verify them.
- Encryption keys and encrypted state payloads.
- The audit log and its integrity.
- Availability of the state service.

### Adversaries

- External attacker without credentials, probing the service boundary.
- Holder of a stolen or copied credential.
- Holder of a legitimate credential attempting operations beyond scope.
- Insider with partial administrative access.
- Attacker in control of a network position, including a nominally
  trusted host.
- Attacker with a copy of the database or backups, without keys.
- Future adversary with quantum computing capability (long-term
  confidentiality and signature forgery risk).

### Trust boundaries

- Between credential holders and the state service: nothing crosses
  without verification at the resource.
- Between the state service and its storage: storage is not trusted to
  enforce authorisation; the service checks scope before every read and
  write.
- Between administrative tooling and the service: administration is a
  scoped operation like any other, separately credentialed and audited.
- Between hosts: host identity is an input to logging and rate
  limiting, never to authorisation. This boundary is where the
  trusted-host bypass operated; the design removes host-based trust
  entirely.

### Attack surfaces

- Credential presentation endpoints.
- State read, write, connection and layer-transition operations.
- Key stores and key-rotation procedures.
- Audit-log writing and reading.
- Backup, export and restore paths.
- Administrative and provisioning interfaces.
- Clock dependence for expiry checks.

### Threats and required protections

| Threat | Required protection (design) |
|---|---|
| Token theft | Short expiry, revocation list checked at use, hardware-backed storage where available, audience binding so a stolen token cannot be replayed to a different resource |
| Replay attacks | Nonces / challenge-response freshness, TLS 1.3 channel binding, expiry windows |
| Token forgery | Ed25519 signatures verified at the resource; unknown or retired keys rejected |
| Privilege escalation | Least-privilege scope checked per operation, state and branch; scope cannot be widened by the holder; administrative scope issued separately |
| Insider abuse | Segregation of duties (issuance, administration and audit are separate scopes), signed append-only audit log, dual control for key ceremonies |
| Host compromise (including trusted-host bypass) | Resource-level authorisation with no host-based grant; see release-blocking requirement below |
| Database compromise | AES-256-GCM encryption of payloads with keys held outside the database; access isolation between tenants/partitions; backups encrypted with separate keys |
| Unauthorised connections | State- and branch-level permission checks on every connection operation, including cross-layer connections |
| Key compromise | Rotation and recovery procedures, credential revocation under compromised keys, retired-key handling for historical verification |
| Future quantum attacks | Cryptographic agility (explicit algorithm identifiers), ML-KEM / ML-DSA migration research track, re-encryption plan for long-lived payloads |
| Denial of service | Rate limiting per credential and per source, bounded request sizes, no expensive operation before cheap verification steps |
| Audit tampering | Append-only log with per-entry hash chaining and periodic signed checkpoints |

### Security assumptions

- Ed25519, AES-256-GCM, ChaCha20-Poly1305, SHA-256/SHA-3 and HKDF
  remain secure at the time of deployment.
- The platform random source is sound.
- Trusted clock error is bounded and stated in policy; expiry checks
  include a small, explicit leeway.
- Issuer keys are generated and stored under the key-management
  requirements above.
- At least one audit-log copy is outside the control of any single
  administrator.

### Residual risks (recorded, not hidden)

- Software-only key storage on devices without hardware backing.
- Clock manipulation within the stated leeway.
- Long-term confidentiality against future quantum capability until a
  post-quantum migration is adjudicated and executed.
- Implementation defects: the design requires independent code review
  and the regression suite below before any release claim.
- Social and procedural attacks on issuance (identity proofing of
  subjects) are out of scope for the cryptographic design and require
  a separate issuance policy.

## Trusted-host bypass — RELEASE-BLOCKING

Status per the Aegis reply (Q19): UNVERIFIED whether fixed. This design
treats the bypass as an open, release-blocking vulnerability until the
regression test below passes against the production implementation and
is independently verified.

Required corrective properties:

1. No code path grants access because a request originates from a
   nominally trusted host, trusted network or trusted process.
2. Identity and permission are validated at the protected resource for
   every operation, with no host-based shortcut.
3. Bypass paths are removed, not merely disabled by configuration.
4. The regression test below is part of the release test baseline and
   must pass on every release candidate.

### Regression test specification

Test identifier: SEC-BYPASS-001 (release-blocking).

Setup: a state service instance with at least one protected state and
one protected connection operation; a test client able to present
requests from a host designated "trusted" in any legacy configuration.

Cases (each must be DENIED with an audit record):

1. Request from the trusted host with no credential → deny.
2. Request from the trusted host with a forged credential (invalid
   signature) → deny.
3. Request from the trusted host with an expired credential → deny.
4. Request from the trusted host with a valid credential whose scope
   does not cover the requested state → deny.
5. Request from the trusted host with a valid credential for a
   different audience → deny.
6. Request from the trusted host with a revoked credential → deny.
7. Direct storage-layer read attempt bypassing the service → deny or
   ciphertext only; no plaintext state data returned.
8. Administrative operation from the trusted host without
   administrative scope → deny.

Control case (must be ALLOWED, proving the test is not trivially
denying everything):

9. Request from any host with a valid, in-scope, unexpired,
   unrevoked credential → allow, with audit record.

Pass criteria: cases 1–8 denied, case 9 allowed, audit records present
for all nine, and a code search confirms no host-based authorisation
branch exists in the release candidate. A test that passes by
confirming a bypass exists is a reproduction of the vulnerability and
is recorded as a FAIL of this specification.

## What this design does not establish

- It does not establish that any existing Q Token implementation
  follows this design.
- It does not establish that the trusted-host bypass is fixed.
- It does not establish issuance policy (who may receive credentials),
  which requires a separate adjudicated decision.
- Quantum-resistant algorithms are a research track, not part of the
  baseline profile.
