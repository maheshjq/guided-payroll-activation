import type { ComponentType } from 'react';
import type { ComponentName } from './types';
import { Heading } from './components/Heading';
import { Text } from './components/Text';
import { Alert } from './components/Alert';
import { MetricTile } from './components/MetricTile';
import { FindingsTable } from './components/FindingsTable';
import { EvidenceList } from './components/EvidenceList';
import { StatusBadge } from './components/StatusBadge';
import { RecommendationList } from './components/RecommendationList';

// Adapted under ref-raa-demo GOV-001 AUTH-059 from Task 16 ui/src/registry.ts (commit 26ebe131).
//
// The single, frozen bridge from a component name (a string in the UISpec)
// to a React component (a function in this codebase).
//
// The renderer resolves names ONLY through this map. There is no dynamic
// import, no `require(name)`, no computed-key lookup outside of this map.
// If a component name is not one of these eight keys, rendering throws.
//
// The vocabulary is fixed by ref-raa-demo GOV-001 HRD-046 D-46-1: three layout components
// (Heading, Text, Alert) and five RAA-specific components. Adding a component
// needs a new governance decision first.
//
// The value type is `ComponentType<any>` because the map covers components
// with different prop shapes; the discriminated union in ./types.ts is
// where per-component typing is enforced. Individual components still
// destructure only their declared props (see ui/src/components/*.tsx).
export const componentRegistry: Readonly<
  Record<ComponentName, ComponentType<any>>
> = Object.freeze({
  Heading,
  Text,
  Alert,
  MetricTile,
  FindingsTable,
  EvidenceList,
  StatusBadge,
  RecommendationList,
});
