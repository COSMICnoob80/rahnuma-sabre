import React, { useState } from 'react';
import { View, Text, ScrollView, StyleSheet, TouchableOpacity, Linking, Platform } from 'react-native';
import {
  RULEBOOK_ENTRIES,
  RULEBOOK_HEADER,
  RULEBOOK_SUBHEAD,
  RULEBOOK_FOOTER,
  CHECK_FOR_UPDATES_LABEL,
  WHAT_CHANGED_HEADER,
} from '../data/rulebook';
import { checkSources, SOURCE_WEB_MESSAGE } from '../services/sourceWatch';
import type { SourceCheckRow } from '../services/sourceWatch';
import { colors } from '../theme/colors';
import { spacing, radius } from '../theme/spacing';
import { typography } from '../theme/typography';
import { Button, Card } from '../components';
import { fonts } from '../utils/fonts';

function openSource(url: string): void {
  try {
    const opened = Linking?.openURL?.(url);
    if (opened && typeof opened.catch === 'function') opened.catch(() => undefined);
  } catch {
    return;
  }
}

export default function RulebookScreen() {
  const [rows, setRows] = useState<SourceCheckRow[] | null>(null);
  const [webBlocked, setWebBlocked] = useState(false);
  const [checking, setChecking] = useState(false);

  const onCheck = async () => {
    if (checking) return;
    setChecking(true);
    try {
      const result = await checkSources(RULEBOOK_ENTRIES, undefined, { platform: Platform.OS });
      setWebBlocked(result.webBlocked);
      setRows(result.webBlocked ? null : result.rows);
    } finally {
      setChecking(false);
    }
  };

  return (
    <View style={styles.screen}>
      <ScrollView style={styles.scroll} contentContainerStyle={styles.content}>
        <Text style={styles.header}>{RULEBOOK_HEADER}</Text>
        <Text style={styles.subhead}>{RULEBOOK_SUBHEAD}</Text>

        <Button label={CHECK_FOR_UPDATES_LABEL} onPress={onCheck} />
        {checking && <Text style={styles.status}>Checking sources…</Text>}
        {webBlocked && <Text style={styles.status}>{SOURCE_WEB_MESSAGE}</Text>}
        {!webBlocked && rows && (
          <View style={styles.changes}>
            <Text style={styles.section}>{WHAT_CHANGED_HEADER}</Text>
            {rows.map((row) => (
              <Text key={row.id} style={styles.changeRow}>
                {`${RULEBOOK_ENTRIES.find((entry) => entry.id === row.id)?.label ?? row.id} — ${row.status}`}
              </Text>
            ))}
          </View>
        )}

        {RULEBOOK_ENTRIES.map((entry) => (
          <Card key={entry.id} style={styles.row}>
            <Text style={styles.label}>{entry.label}</Text>
            <Text style={styles.value}>{entry.value}</Text>
            <Text style={styles.meta}>{entry.sourceLabel}</Text>
            <Text style={styles.meta}>
              {`Source date: ${entry.sourceDate} · Checked: ${entry.checkedDate}`}
            </Text>
            <Text style={styles.note}>{entry.note}</Text>
            <TouchableOpacity onPress={() => openSource(entry.sourceUrl)} accessibilityRole="link">
              <Text style={styles.link}>{entry.sourceUrl}</Text>
            </TouchableOpacity>
          </Card>
        ))}

        <Text style={styles.footer}>{RULEBOOK_FOOTER}</Text>
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, backgroundColor: colors.background },
  scroll: { flex: 1 },
  content: { padding: spacing.lg, paddingBottom: spacing.xxl },
  header: {
    color: colors.textPrimary,
    fontSize: 13,
    fontFamily: fonts.bold,
    letterSpacing: 1.8,
    marginTop: spacing.sm,
  },
  subhead: {
    color: colors.textSecondary,
    fontSize: 12,
    fontFamily: fonts.regular,
    marginTop: spacing.xs,
    marginBottom: spacing.lg,
  },
  status: {
    color: colors.textSecondary,
    fontSize: 12,
    fontFamily: fonts.regular,
    marginTop: spacing.sm,
  },
  changes: {
    backgroundColor: colors.surfaceSunken,
    borderWidth: 1,
    borderColor: colors.border,
    borderRadius: radius.md,
    padding: spacing.md,
    marginTop: spacing.md,
  },
  section: {
    color: colors.textSecondary,
    fontSize: 10.5,
    fontFamily: fonts.bold,
    letterSpacing: 1.2,
    marginBottom: spacing.xs,
  },
  changeRow: {
    color: colors.textPrimary,
    fontSize: 12,
    fontFamily: fonts.regular,
    paddingVertical: 2,
  },
  row: { marginTop: spacing.md, paddingVertical: spacing.lg },
  label: {
    color: colors.textSecondary,
    fontSize: 11,
    fontFamily: fonts.bold,
    letterSpacing: 1,
  },
  value: {
    color: colors.textPrimary,
    fontSize: 16,
    fontFamily: fonts.bold,
    marginTop: spacing.xs,
  },
  meta: {
    color: colors.textSecondary,
    fontSize: 11,
    fontFamily: fonts.regular,
    marginTop: spacing.xs,
  },
  note: {
    color: colors.textMuted,
    fontSize: 11,
    fontFamily: fonts.regular,
    marginTop: spacing.sm,
  },
  link: {
    color: colors.accent,
    fontSize: 10.5,
    fontFamily: fonts.regular,
    marginTop: spacing.sm,
  },
  footer: {
    color: colors.textMuted,
    fontSize: 10.5,
    lineHeight: 16,
    marginTop: spacing.lg,
    textAlign: 'center',
    fontFamily: fonts.regular,
  },
});
