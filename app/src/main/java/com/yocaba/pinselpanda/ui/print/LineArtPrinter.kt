package com.yocaba.pinselpanda.ui.print

import android.content.Context
import android.graphics.RectF
import android.os.Bundle
import android.os.CancellationSignal
import android.os.ParcelFileDescriptor
import android.print.PageRange
import android.print.PrintAttributes
import android.print.PrintDocumentAdapter
import android.print.PrintDocumentInfo
import android.print.PrintManager
import android.print.pdf.PrintedPdfDocument
import com.yocaba.pinselpanda.domain.model.LineArt
import com.yocaba.pinselpanda.ui.lineart.LineArtRenderer
import java.io.FileOutputStream
import java.io.IOException
import java.util.Locale

/** Countries that use US Letter rather than A4. */
private val LETTER_COUNTRIES = setOf("US", "CA", "MX", "PH", "CL", "CO", "VE")

/** Page margin in PDF points (1/72 inch), on top of the printer's own minimum margins: ~10 mm. */
private const val MARGIN = 28f

/**
 * Opens the system print dialog for one page. Defaults: the local paper size, the artwork's
 * orientation, and black-and-white to save color ink. [context] must be an Activity.
 */
fun printLineArt(context: Context, art: LineArt, jobName: String) {
    val media = if (Locale.getDefault().country in LETTER_COUNTRIES) {
        PrintAttributes.MediaSize.NA_LETTER
    } else {
        PrintAttributes.MediaSize.ISO_A4
    }
    val attributes = PrintAttributes.Builder()
        .setMediaSize(if (art.isLandscape) media.asLandscape() else media.asPortrait())
        .setColorMode(PrintAttributes.COLOR_MODE_MONOCHROME)
        .build()
    context.getSystemService(PrintManager::class.java)
        .print(jobName, LineArtPrintAdapter(context, art, jobName), attributes)
}

private class LineArtPrintAdapter(
    private val context: Context,
    art: LineArt,
    private val jobName: String,
) : PrintDocumentAdapter() {

    private val renderer = LineArtRenderer(art)
    private var attributes: PrintAttributes? = null

    override fun onLayout(
        oldAttributes: PrintAttributes?,
        newAttributes: PrintAttributes,
        cancellationSignal: CancellationSignal,
        callback: LayoutResultCallback,
        extras: Bundle?,
    ) {
        if (cancellationSignal.isCanceled) {
            callback.onLayoutCancelled()
            return
        }
        attributes = newAttributes
        val info = PrintDocumentInfo.Builder("$jobName.pdf")
            .setContentType(PrintDocumentInfo.CONTENT_TYPE_DOCUMENT)
            .setPageCount(1)
            .build()
        callback.onLayoutFinished(info, newAttributes != oldAttributes)
    }

    override fun onWrite(
        pages: Array<out PageRange>,
        destination: ParcelFileDescriptor,
        cancellationSignal: CancellationSignal,
        callback: WriteResultCallback,
    ) {
        val document = PrintedPdfDocument(context, checkNotNull(attributes))
        try {
            val page = document.startPage(0)
            val content = RectF(page.info.contentRect).apply { inset(MARGIN, MARGIN) }
            renderer.draw(page.canvas, content)
            document.finishPage(page)
            if (cancellationSignal.isCanceled) {
                callback.onWriteCancelled()
                return
            }
            FileOutputStream(destination.fileDescriptor).use(document::writeTo)
            callback.onWriteFinished(arrayOf(PageRange.ALL_PAGES))
        } catch (e: IOException) {
            callback.onWriteFailed(e.localizedMessage)
        } finally {
            document.close()
        }
    }
}
